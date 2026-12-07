from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Avg, Count, IntegerField, OuterRef, Q, Subquery, Sum, Value
from django.db.models.functions import Coalesce
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import CheckoutForm, ProductReviewForm, RegistrationForm
from .models import Order, OrderItem, Product, Review


def home(request):
    category = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()
    sort = request.GET.get('sort', 'featured')
    under_1000 = request.GET.get('under_1000') == '1'
    products = Product.objects.annotate(
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
        purchase_count=Count('orderitem', distinct=True),
    )
    if category:
        products = products.filter(category__iexact=category)
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(category__icontains=query) | Q(description__icontains=query)
        )
    if under_1000:
        products = products.filter(price__lte=1000)
    if sort == 'price-low':
        products = products.order_by('price', 'name')
    elif sort == 'price-high':
        products = products.order_by('-price', 'name')
    elif sort == 'popular':
        products = products.order_by('-purchase_count', '-featured', 'name')
    elif sort == 'newest':
        products = products.order_by('-id')
    else:
        products = products.order_by('-featured', '-id')

    wishlist_ids = [int(product_id) for product_id in request.session.get('wishlist', [])]
    categories = Product.objects.order_by('category').values_list('category', flat=True).distinct()
    featured_products = Product.objects.filter(featured=True).order_by('-id').annotate(
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
    )[:4]
    heritage_products = Product.objects.filter(category='Indian Ethnic Wear').annotate(
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
    )[:4]
    new_arrivals = Product.objects.annotate(
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
    ).order_by('-id')[:4]
    best_sellers = Product.objects.annotate(
        purchase_count=Coalesce(
            Subquery(
                OrderItem.objects.filter(product_id=OuterRef('pk'))
                .values('product_id')
                .annotate(total=Sum('quantity'))
                .values('total'),
                output_field=IntegerField(),
            ),
            Value(0),
        ),
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
    ).filter(purchase_count__gt=0).order_by('-purchase_count', 'name')[:4]
    return render(request, 'shop/home.html', {
        'products': products,
        'categories': categories,
        'active_category': category,
        'query': query,
        'sort': sort,
        'wishlist_ids': wishlist_ids,
        'featured_products': featured_products,
        'heritage_products': heritage_products,
        'new_arrivals': new_arrivals,
        'best_sellers': best_sellers,
        'under_1000': under_1000,
    })


def product_detail(request, product_id):
    product = get_object_or_404(
        Product.objects.annotate(rating_average=Avg('reviews__rating'), review_count=Count('reviews')),
        id=product_id,
    )
    review_form = ProductReviewForm()
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('shop:login')
        review_form = ProductReviewForm(request.POST)
        if review_form.is_valid():
            Review.objects.update_or_create(
                product=product,
                user=request.user,
                defaults={
                    'rating': review_form.cleaned_data['rating'],
                    'comment': review_form.cleaned_data['comment'],
                },
            )
            messages.success(request, 'Your review has been saved.')
            return redirect('shop:product_detail', product_id=product.id)
    related = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    wishlist_ids = [int(product_id) for product_id in request.session.get('wishlist', [])]
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'related': related,
        'reviews': product.reviews.select_related('user').all(),
        'review_form': review_form,
        'is_wishlisted': product.id in wishlist_ids,
    })


def _cart(request):
    return request.session.setdefault('cart', {})


def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = _cart(request)
    key = str(product.id)
    try:
        quantity = max(1, int(request.POST.get('quantity', 1)))
    except (TypeError, ValueError):
        quantity = 1
    if not product.stock:
        messages.error(request, f'{product.name} is currently out of stock.')
        next_url = request.POST.get('next', '')
        if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
            return redirect(next_url)
        return redirect('shop:cart')
    cart[key] = min(cart.get(key, 0) + quantity, product.stock)
    request.session.modified = True
    messages.success(request, f'{product.name} added to your cart.')
    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('shop:cart')


def cart_view(request):
    cart = _cart(request)
    items = []
    total = 0
    for product_id, quantity in cart.items():
        product = Product.objects.filter(id=int(product_id)).first()
        if product:
            subtotal = product.price * quantity
            total += subtotal
            items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return render(request, 'shop/cart.html', {'items': items, 'total': total})


def cart_update(request, product_id):
    cart = _cart(request)
    key = str(product_id)
    quantity = max(0, int(request.POST.get('quantity', 1)))
    product = get_object_or_404(Product, id=product_id)
    if quantity:
        cart[key] = min(quantity, product.stock)
    else:
        cart.pop(key, None)
    request.session.modified = True
    return redirect('shop:cart')


def cart_remove(request, product_id):
    cart = _cart(request)
    cart.pop(str(product_id), None)
    request.session.modified = True
    return redirect('shop:cart')


def wishlist(request):
    wishlist_ids = [int(product_id) for product_id in request.session.get('wishlist', [])]
    products = Product.objects.filter(id__in=wishlist_ids).annotate(
        rating_average=Avg('reviews__rating'),
        review_count=Count('reviews', distinct=True),
    )
    return render(request, 'shop/wishlist.html', {
        'products': products,
        'wishlist_ids': wishlist_ids,
    })


@require_POST
def wishlist_toggle(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_ids = request.session.get('wishlist', [])
    key = str(product.id)
    if key in wishlist_ids or product.id in wishlist_ids:
        wishlist_ids = [int(item) for item in wishlist_ids if int(item) != product.id]
        messages.info(request, f'{product.name} removed from your wishlist.')
    else:
        wishlist_ids = [int(item) for item in wishlist_ids]
        wishlist_ids.append(product.id)
        messages.success(request, f'{product.name} saved to your wishlist.')
    request.session['wishlist'] = wishlist_ids
    request.session.modified = True
    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('shop:wishlist')


@login_required
def checkout(request):
    cart = _cart(request)
    if not cart:
        return redirect('shop:cart')

    items = []
    total = 0
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(user=request.user, total=total, **form.cleaned_data)
            for item in items:
                product = item['product']
                OrderItem.objects.create(order=order, product=product, quantity=item['quantity'], price=product.price)
                product.stock -= item['quantity']
                product.save(update_fields=['stock'])
            request.session['cart'] = {}
            return render(
                request,
                'shop/order_success.html',
                {'order': order},
            )
    else:
        form = CheckoutForm(initial={'full_name': request.user.get_full_name(), 'email': request.user.email})
    return render(request, 'shop/checkout.html', {'form': form, 'items': items, 'total': total})


@login_required
def orders(request):
    return render(request, 'shop/orders.html', {'orders': request.user.orders.prefetch_related('items__product')})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('shop:home')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('shop:home')
    else:
        form = RegistrationForm()
    return render(request, 'shop/auth.html', {'form': form, 'title': 'Create account', 'action': 'register'})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('shop:home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(request.GET.get('next', 'shop:home'))
    else:
        form = AuthenticationForm()
    return render(request, 'shop/auth.html', {'form': form, 'title': 'Welcome back', 'action': 'login'})
