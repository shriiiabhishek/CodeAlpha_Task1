from decimal import Decimal
from io import StringIO

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Order, OrderItem, Product, Review


class StoreTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Test headphones',
            category='Electronics',
            description='Test product',
            price='89.99',
            image='https://example.com/headphones.jpg',
            stock=10,
        )

    def test_home_page_and_product_detail(self):
        response = self.client.get(reverse('shop:home'))
        self.assertEqual(response.status_code, 200)
        response = self.client.get(reverse('shop:product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)

    def test_add_product_to_cart(self):
        response = self.client.get(reverse('shop:cart_add', args=[self.product.id]))
        self.assertRedirects(response, reverse('shop:cart'), fetch_redirect_response=False)
        cart = self.client.session['cart']
        self.assertEqual(cart[str(self.product.id)], 1)

    def test_anonymous_checkout_redirects_to_login(self):
        response = self.client.get(reverse('shop:checkout'))
        expected_url = f"{reverse('shop:login')}?next={reverse('shop:checkout')}"
        self.assertRedirects(response, expected_url, fetch_redirect_response=False)

    def test_successful_login(self):
        user = User.objects.create_user(
            username='customer',
            email='customer@example.com',
            password='valid-test-password',
        )

        response = self.client.post(
            reverse('shop:login'),
            {'username': 'customer', 'password': 'valid-test-password'},
        )

        self.assertRedirects(response, reverse('shop:home'), fetch_redirect_response=False)

    def test_search_and_category_filters(self):
        Product.objects.create(
            name='Aarav laptop',
            category='Electronics',
            description='A laptop for work',
            price='1200.00',
            image='https://example.com/laptop.jpg',
            stock=3,
        )

        response = self.client.get(reverse('shop:home'), {'q': 'headphones'})
        self.assertEqual(
            [product.id for product in response.context['products']],
            [self.product.id],
        )
        response = self.client.get(reverse('shop:home'), {'category': 'Electronics'})
        self.assertEqual(len(response.context['products']), 2)
        response = self.client.get(
            reverse('shop:home'),
            {'category': 'Electronics', 'sort': 'price-high'},
        )
        self.assertEqual(
            [product.price for product in response.context['products']],
            [Product.objects.get(name='Aarav laptop').price, Decimal('89.99')],
        )

    def test_wishlist_can_add_and_remove_a_product(self):
        url = reverse('shop:wishlist_toggle', args=[self.product.id])

        response = self.client.post(url)
        self.assertRedirects(response, reverse('shop:wishlist'), fetch_redirect_response=False)
        self.assertEqual(self.client.session['wishlist'], [self.product.id])

        self.client.post(url)
        self.assertEqual(self.client.session['wishlist'], [])

    def test_review_is_saved_and_updated_per_user(self):
        user = User.objects.create_user(username='reviewer', password='local-only')
        self.client.force_login(user)
        url = reverse('shop:product_detail', args=[self.product.id])

        self.client.post(url, {'rating': 4, 'comment': 'Comfortable and useful.'})
        self.client.post(url, {'rating': 5, 'comment': 'Still a good product.'})

        review = Review.objects.get(product=self.product, user=user)
        self.assertEqual(review.rating, 5)
        self.assertEqual(review.comment, 'Still a good product.')
        self.assertEqual(Review.objects.filter(product=self.product).count(), 1)

    def test_catalog_seed_is_complete_and_idempotent(self):
        call_command('seed_store', stdout=StringIO())
        first_count = Product.objects.count()
        seeded_product = Product.objects.get(name='Anaya Floral Lehenga Set')
        seeded_product.image = 'https://example.com/temporary.jpg'
        seeded_product.stock = 7
        seeded_product.save(update_fields=['image', 'stock'])
        call_command('seed_store', stdout=StringIO())
        seeded_product.refresh_from_db()

        self.assertEqual(first_count - 1, 101)
        self.assertEqual(Product.objects.count(), first_count)
        self.assertIn('photo-1610030469983-98e550d6193c', seeded_product.image)
        self.assertEqual(seeded_product.stock, 7)
        self.assertEqual(
            Product.objects.values_list('category', flat=True).distinct().count(),
            20,
        )
        self.assertEqual(
            Product.objects.filter(category='Pooja & Spiritual Products').count(),
            5,
        )

    def test_checkout_saves_order_to_database_and_confirms(self):
        user = User.objects.create_user(username='buyer', password='local-only')
        self.client.force_login(user)
        session = self.client.session
        session['cart'] = {str(self.product.pk): 2}
        session.save()

        response = self.client.post(
            reverse('shop:checkout'),
            {
                'full_name': 'Buyer Name',
                'email': 'buyer@example.com',
                'address': '1 Main Street',
                'city': 'Pune',
                'postal_code': '411001',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ORDER CONFIRMED')
        self.assertNotContains(response, 'cloud copy failed')
        order = Order.objects.get(user=user)
        self.assertEqual(order.total, Decimal('179.98'))
        self.assertEqual(OrderItem.objects.get(order=order).quantity, 2)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 8)
