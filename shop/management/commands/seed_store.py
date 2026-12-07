from django.core.management.base import BaseCommand

from shop.models import Product


PRODUCTS = [
    ('Aarav 5G Smartphone', 'Electronics', 'A bright, responsive smartphone with a high-resolution display and all-day battery.', '24999.00', 'photo-1511707171634-5f897ff02aa9', True),
    ('WorkMate Pro Laptop', 'Electronics', 'A lightweight everyday laptop suited to study, work and creative projects.', '64999.00', 'photo-1496181133206-80ce9b88a853', True),
    ('Saras 11-inch Tablet', 'Electronics', 'A versatile tablet for reading, video calls and entertainment on the go.', '21999.00', 'photo-1544244015-0df4b3ffc6b0', False),
    ('SurTaal Wireless Earbuds', 'Electronics', 'Compact wireless earbuds with a charging case and clear calls.', '3499.00', 'photo-1590658268037-6bf12165a8df', False),
    ('Utsav 4K Smart Television', 'Electronics', 'A 4K smart television for streaming, films and family viewing.', '42999.00', 'photo-1593359677879-a4bb92f829d1', True),
    ('Drishti Mirrorless Camera', 'Electronics', 'A compact mirrorless camera for travel, portraits and everyday photography.', '74999.00', 'photo-1516035069371-29a1b244cc32', False),

    ('Nehru Collar Cotton Kurta', "Men's Fashion", 'A breathable cotton kurta with a clean collar and an easy everyday fit.', '1899.00', 'photo-1598033129183-c4f50c736f10', True),
    ('Indigo Block Print Shirt', "Men's Fashion", 'A relaxed indigo shirt with a subtle printed pattern for casual days.', '1499.00', 'photo-1602810318383-e386cc2a3ccf', False),
    ('Classic Straight-Fit Denim', "Men's Fashion", 'Versatile mid-rise denim designed for comfortable daily wear.', '2299.00', 'photo-1542272604-787c3835535d', False),
    ('Monsoon Lightweight Jacket', "Men's Fashion", 'A practical light layer for breezy evenings and changing weather.', '3299.00', 'photo-1551028719-00167b16eac5', False),
    ('Everyday Leather-Look Loafers', "Men's Fashion", 'Smart slip-on loafers with a cushioned footbed for long days.', '2799.00', 'photo-1614252235316-8c857d38b5f4', False),

    ('Royal Banarasi Silk Saree', "Women's Fashion", 'A festive silk saree with an intricate gold-toned woven border.', '8499.00', 'photo-1610030469983-98e550d6193c', True),
    ('Anaya Floral Lehenga Set', "Women's Fashion", 'A graceful occasion-ready lehenga set with delicate floral detailing.', '11999.00', 'photo-1610030469983-98e550d6193c', True),
    ('Lucknow Chikankari Kurti', "Women's Fashion", 'A soft, airy kurti with fine chikankari-inspired embroidery.', '2499.00', 'photo-1585487000160-6ebcfceb0d03', False),
    ('Everyday Cotton Salwar Suit', "Women's Fashion", 'A coordinated cotton suit set made for comfortable all-day wear.', '3199.00', 'photo-1596783074918-c84cb06531ca', False),
    ('Mira Quilted Handbag', "Women's Fashion", 'A structured handbag with practical compartments for daily essentials.', '3899.00', 'photo-1584917865442-de89df76afd3', False),

    ('Little Lotus Cotton Kurta Set', 'Kids & Baby', 'A soft cotton kurta set designed for easy movement and festive moments.', '1199.00', 'photo-1519238263530-99bdd11df2ea', True),
    ('Tara Rainbow Building Blocks', 'Kids & Baby', 'Colourful building blocks that encourage creative play and coordination.', '899.00', 'photo-1599623560574-39d485900c95', False),
    ('CloudSoft Baby Sleepsuit', 'Kids & Baby', 'A gentle, easy-change sleepsuit made for cosy naps and bedtime.', '699.00', 'photo-1519689680058-324335c77eba', False),
    ('Peacock Story Plush Toy', 'Kids & Baby', 'A friendly, soft plush companion for playtime and quiet moments.', '799.00', 'photo-1559454403-b8fb88521f11', False),
    ('Neem & Oat Baby Care Set', 'Kids & Baby', 'A simple baby-care gift set with everyday bath and moisturising essentials.', '1299.00', 'photo-1608248543803-ba4f8c70ae0b', False),

    ('Kadai Heritage Cookware Set', 'Home & Kitchen', 'A durable cookware set for everyday Indian cooking and family meals.', '4999.00', 'photo-1556911220-bff31c812dba', True),
    ('Masala Dabba Spice Box', 'Home & Kitchen', 'A stainless-steel spice box with individual cups for kitchen essentials.', '1199.00', 'photo-1596040033229-a9821ebd058d', False),
    ('Saanjh Teakwood Coffee Table', 'Home & Kitchen', 'A clean-lined coffee table that brings warm wood tones to a living room.', '12499.00', 'photo-1499933374294-4584851497cc', False),
    ('Breeze 1200W Mixer Grinder', 'Home & Kitchen', 'A practical mixer grinder for chutneys, batters and daily preparation.', '3499.00', 'photo-1585515320310-259814833e62', False),
    ('Handwoven Cotton Cushion Pair', 'Home & Kitchen', 'Textured cotton cushion covers in versatile earthy colours.', '999.00', 'photo-1584100936595-c0654b55a2e2', False),

    ('Kumkumadi Glow Face Serum', 'Beauty & Personal Care', 'A lightweight facial serum for a comfortable, hydrated skin feel.', '799.00', 'photo-1608248543803-ba4f8c70ae0b', True),
    ('Rosewater Daily Face Mist', 'Beauty & Personal Care', 'A refreshing face mist for a quick moisture boost through the day.', '349.00', 'photo-1601049541289-9b1b7bbbfe19', False),
    ('Sandalwood Matte Lip Colour', 'Beauty & Personal Care', 'A smooth matte lip colour in a versatile warm rose shade.', '599.00', 'photo-1586495777744-4413f21062fa', False),
    ('Coconut Silk Hair Care Duo', 'Beauty & Personal Care', 'A shampoo and conditioner duo for a simple, nourishing hair routine.', '699.00', 'photo-1608571423902-eed4a5ad8108', False),
    ('Monsoon Jasmine Eau de Parfum', 'Beauty & Personal Care', 'A floral fragrance with soft jasmine notes for day-to-evening wear.', '1499.00', 'photo-1594035910387-fea47794261f', False),

    ('Shakti Chakki-Fresh Atta 5 kg', 'Grocery & Food', 'Whole-wheat atta for everyday rotis, parathas and home baking.', '299.00', 'photo-1509440159596-0249088772ff', True),
    ('Deccan Sona Masoori Rice 5 kg', 'Grocery & Food', 'Light, aromatic rice suited to daily meals and regional recipes.', '449.00', 'photo-1586201375761-83865001e31c', False),
    ('Indian Masala Gift Box', 'Grocery & Food', 'A kitchen gift box with a selection of familiar Indian ground spices.', '799.00', 'photo-1596040033229-a9821ebd058d', True),
    ('Rajma & Chana Dal Pantry Pack', 'Grocery & Food', 'A convenient pantry pair for comforting curries and wholesome meals.', '389.00', 'photo-1515543904379-3d757afe72e4', False),
    ('Masala Chai & Nankhatai Hamper', 'Grocery & Food', 'A tea-time assortment with spiced chai blend and crisp biscuits.', '599.00', 'photo-1544787219-7f47ccb76574', False),

    ('Kanjeevaram Wedding Saree', 'Indian Ethnic Wear', 'A wedding-ready silk saree with a rich contrast border and classic drape.', '14999.00', 'photo-1610030469983-98e550d6193c', True),
    ('Kutch Bandhani Dupatta', 'Indian Ethnic Wear', 'A colourful dupatta with a traditional bandhani-inspired dotted pattern.', '1899.00', 'photo-1597983073493-88cd35cf93b0', False),
    ('Jaipur Printed Suit Set', 'Indian Ethnic Wear', 'A coordinated suit set with a vibrant block-print-inspired pattern.', '4299.00', 'photo-1596783074918-c84cb06531ca', True),
    ('Kashmiri Pashmina-Feel Shawl', 'Indian Ethnic Wear', 'A soft, lightweight shawl with a delicate paisley-inspired design.', '3299.00', 'photo-1601924994987-69e26d50dc26', False),
    ('Lucknowi Chikankari Menswear Kurta', 'Indian Ethnic Wear', 'A classic occasion kurta featuring subtle chikankari-inspired detailing.', '2999.00', 'photo-1598033129183-c4f50c736f10', False),

    ('Meenakari Floral Jhumka Earrings', 'Jewellery & Accessories', 'Lightweight statement jhumkas with colourful enamel-inspired accents.', '1299.00', 'photo-1535632066927-ab7c9ab60908', True),
    ('Temple Motif Layered Necklace', 'Jewellery & Accessories', 'A layered necklace with traditional temple-inspired motifs.', '2499.00', 'photo-1599643478518-a784e5dc4c8f', False),
    ('Kundan-Style Festive Bangles', 'Jewellery & Accessories', 'A set of festive bangles with sparkling stone-inspired detailing.', '999.00', 'photo-1611652022419-a9419f74343d', False),
    ('Minimal Dial Everyday Watch', 'Jewellery & Accessories', 'A clean, easy-to-read watch with a comfortable everyday strap.', '2199.00', 'photo-1523275335684-37898b6baf30', False),
    ('Mogra Pearl Hair Accessory Set', 'Jewellery & Accessories', 'A coordinated set of pearl-look hair pins for celebrations and events.', '699.00', 'photo-1617038220319-276d3cfab638', False),

    ('Rajasthani Handcrafted Jutti', 'Footwear', 'A colourful jutti with embroidered-style accents and a cushioned insole.', '1799.00', 'photo-1600185365483-26d7a4cc7519', True),
    ('Everyday White Court Sneakers', 'Footwear', 'Versatile low-top sneakers with a padded collar for daily comfort.', '2499.00', 'photo-1542291026-7eec264c27ff', False),
    ('Kolhapuri-Style Comfort Sandals', 'Footwear', 'Open sandals with a supportive footbed and classic braided detailing.', '1299.00', 'photo-1562273138-f46be4ebdf33', False),
    ('Office Classic Formal Shoes', 'Footwear', 'Polished lace-up shoes with a flexible sole for work and occasions.', '3299.00', 'photo-1614252235316-8c857d38b5f4', False),
    ('Monsoon Grip Slides', 'Footwear', 'Easy-clean slides with a textured footbed and dependable everyday grip.', '799.00', 'photo-1603487742131-4160ec999306', False),

    ('Club Cricket Starter Kit', 'Sports & Fitness', 'A beginner-friendly cricket kit with bat, ball and protective essentials.', '3999.00', 'photo-1531415074968-036ba1b575da', True),
    ('Breathe Easy Yoga Mat', 'Sports & Fitness', 'A cushioned, grippy yoga mat for home practice and stretching.', '1199.00', 'photo-1599447421416-3414500d18a5', False),
    ('Adjustable Dumbbell Pair', 'Sports & Fitness', 'Compact adjustable dumbbells for strength training at home.', '2999.00', 'photo-1583454110551-21f2fa2afe61', False),
    ('Pro Badminton Racquet Set', 'Sports & Fitness', 'A pair of lightweight racquets with shuttlecocks for casual games.', '1699.00', 'photo-1626224583764-f87db24ac4ea', False),
    ('Trail Run Hydration Bottle', 'Sports & Fitness', 'A reusable sports bottle with a leak-resistant lid for active days.', '499.00', 'photo-1602143407151-7111542de6e8', False),

    ('Amar Chitra Katha Classics Set', 'Books & Stationery', 'A colourful illustrated collection inspired by stories from Indian culture.', '1299.00', 'photo-1512820790803-83ca734da794', True),
    ('NCERT Study Companion Pack', 'Books & Stationery', 'A useful study bundle with subject revision guides and practice notes.', '899.00', 'photo-1456513080510-7bf3a84b82f8', False),
    ('Jaipur Motif Ruled Notebook Set', 'Books & Stationery', 'A set of ruled notebooks with bright, Indian-inspired cover patterns.', '399.00', 'photo-1531346878377-a5be20888e57', False),
    ('SmoothFlow Gel Pen Collection', 'Books & Stationery', 'A colourful collection of smooth-writing pens for notes and journaling.', '249.00', 'photo-1455390582262-044cdead277a', False),
    ('Brass Bookmark Gift Set', 'Books & Stationery', 'A set of slim decorative bookmarks for readers and thoughtful gifting.', '549.00', 'photo-1519682337058-a94d519337bc', False),

    ('RoadMate Dashboard Phone Mount', 'Automobile', 'An adjustable dashboard mount that keeps a phone visible while parked or navigating.', '699.00', 'photo-1503376780353-7e6692767b70', True),
    ('Monsoon Microfibre Car Care Kit', 'Automobile', 'A practical set of soft cloths for cleaning vehicle interiors and glass.', '599.00', 'photo-1486262715619-67b85e0b08d3', False),
    ('Rider Reflective Helmet', 'Automobile', 'A protective everyday riding helmet with reflective detailing.', '1899.00', 'photo-1558981806-ec527fa84c39', False),
    ('Universal Bike Phone Holder', 'Automobile', 'A handlebar phone holder with an adjustable grip for compatible bikes.', '499.00', 'photo-1485965120184-e220f721d03e', False),
    ('Compact Tyre Inflator', 'Automobile', 'A portable electric inflator for convenient tyre top-ups on the road.', '2299.00', 'photo-1486262715619-67b85e0b08d3', False),

    ('Himalaya Trail Daypack 28L', 'Travel & Luggage', 'A comfortable daypack with organised compartments for short trips.', '2499.00', 'photo-1553062407-98eeb64c6a62', True),
    ('CabinMate Hardcase Suitcase', 'Travel & Luggage', 'A lightweight cabin suitcase with smooth wheels and an organised interior.', '5499.00', 'photo-1565026057447-bc90a3dceb87', True),
    ('Foldaway Travel Neck Pillow', 'Travel & Luggage', 'A compact neck pillow designed to make journeys more comfortable.', '699.00', 'photo-1504851149312-7a075b496cc7', False),
    ('Canvas Weekend Duffel Bag', 'Travel & Luggage', 'A roomy carryall with a shoulder strap for weekends and gym visits.', '1899.00', 'photo-1553062407-98eeb64c6a62', False),
    ('Travel Organiser Pouch Set', 'Travel & Luggage', 'A set of zip pouches to keep small travel essentials neatly sorted.', '799.00', 'photo-1491637639811-60e2756cc1c7', False),

    ('Madhubani Art Wall Painting', 'Home Decor & Handicrafts', 'A colourful folk-art-inspired print that adds character to a gallery wall.', '2499.00', 'photo-1579783902614-a3fb3927b6a5', True),
    ('Jaipur Blue Pottery Vase', 'Home Decor & Handicrafts', 'A decorative ceramic vase with a blue pattern inspired by Jaipur craft traditions.', '1799.00', 'photo-1578500494198-246f612d3b3d', True),
    ('Brass Antique-Style Pooja Diya', 'Home Decor & Handicrafts', 'A brass-finish diya with an ornamental silhouette for a home altar or display.', '899.00', 'photo-1603006905003-be475563bc59', False),
    ('Hand-Finished Wooden Decor Tray', 'Home Decor & Handicrafts', 'A versatile wooden tray for displaying keepsakes or serving refreshments.', '1199.00', 'photo-1618221195710-dd6b41faaea6', False),
    ('Carved Lotus Tealight Holder', 'Home Decor & Handicrafts', 'A lotus-inspired tealight holder for a warm accent on a table or shelf.', '699.00', 'photo-1602874801007-bd458bb1b8b6', False),

    ('Monstera Deliciosa Indoor Plant', 'Gardening & Plants', 'A leafy indoor plant supplied in a nursery pot, ready to style at home.', '799.00', 'photo-1501004318641-b39e6451bec6', True),
    ('Tulsi Sacred Basil Plant', 'Gardening & Plants', 'A fragrant basil plant for a sunny balcony, patio or kitchen garden.', '299.00', 'photo-1416879595882-3373a0480b5b', False),
    ('Terracotta Planter Duo', 'Gardening & Plants', 'Two breathable terracotta pots for herbs, succulents and small plants.', '499.00', 'photo-1485955900006-10f4d324d411', False),
    ('Balcony Garden Tool Kit', 'Gardening & Plants', 'A compact set of everyday hand tools for potting and balcony gardening.', '899.00', 'photo-1416879595882-3373a0480b5b', False),
    ('Neem Natural Potting Mix 5 kg', 'Gardening & Plants', 'A ready-to-use potting mix for common indoor and balcony plants.', '349.00', 'photo-1585320806297-9794b3e4eeae', False),

    ('Wholesome Chicken Adult Dog Food', 'Pet Supplies', 'A balanced dry-food recipe for adult dogs, packed in a resealable bag.', '1199.00', 'photo-1589924691995-400dc9ecc119', True),
    ('Catnip Playtime Toy Set', 'Pet Supplies', 'A playful selection of soft toys to keep indoor cats engaged.', '499.00', 'photo-1545249390-6bdfa286032f', False),
    ('Gentle Coat Grooming Brush', 'Pet Supplies', 'A comfortable grooming brush for routine coat care at home.', '399.00', 'photo-1516734212186-a967f81ad0d7', False),
    ('Comfy Paw Cotton Pet Bed', 'Pet Supplies', 'A soft, washable pet bed with a supportive padded base.', '1899.00', 'photo-1541599540903-216a46ca1dc0', False),
    ('Stainless Pet Feeding Bowl Pair', 'Pet Supplies', 'A durable set of two easy-clean bowls for food and fresh water.', '699.00', 'photo-1583337130417-3346a1be7dee', False),

    ('PixelPlay Wireless Controller', 'Gaming & Technology', 'A responsive wireless game controller with a comfortable ergonomic grip.', '2999.00', 'photo-1600080972464-8e5f35f63d08', True),
    ('RGB Mechanical Gaming Keyboard', 'Gaming & Technology', 'A tactile mechanical keyboard with adjustable lighting for gaming and work.', '3499.00', 'photo-1595225476474-87563907a212', True),
    ('Precision RGB Gaming Mouse', 'Gaming & Technology', 'A lightweight gaming mouse with adjustable sensitivity and programmable buttons.', '1299.00', 'photo-1527814050087-3793815479db', False),
    ('Surround Sound Gaming Headset', 'Gaming & Technology', 'A cushioned over-ear headset with a flexible microphone for team play.', '2499.00', 'photo-1599669454699-248893623440', False),
    ('USB-C Multiport Hub 6-in-1', 'Gaming & Technology', 'A compact multiport hub for connecting everyday laptop accessories.', '1799.00', 'photo-1625842268584-8f3296236761', False),

    ('ErgoMesh Office Chair', 'Office & Study Essentials', 'An adjustable mesh chair designed for supportive work-from-home sessions.', '8999.00', 'photo-1497366754035-f200968a6e72', True),
    ('Sit-Stand Study Desk', 'Office & Study Essentials', 'A spacious desk with a simple height-adjustable frame for focused work.', '12499.00', 'photo-1497366754035-f200968a6e72', True),
    ('Bamboo Desk Organiser', 'Office & Study Essentials', 'A compact organiser for pens, notes and small desk essentials.', '899.00', 'photo-1498050108023-c5249f4df085', False),
    ('LED Study Lamp with Dimmer', 'Office & Study Essentials', 'An adjustable desk lamp with brightness settings for reading and study.', '1499.00', 'photo-1507473885765-e6ed057f782c', False),
    ('Daily Planner & Sticky Notes Set', 'Office & Study Essentials', 'A practical planning set for organising tasks, reminders and study notes.', '499.00', 'photo-1455390582262-044cdead277a', False),

    ('Traditional Brass Pooja Thali', 'Pooja & Spiritual Products', 'A brass-finish puja plate set for arranging daily worship essentials.', '1599.00', 'photo-1603006905003-be475563bc59', True),
    ('Handcrafted Clay Festival Diyas', 'Pooja & Spiritual Products', 'A set of traditional clay diyas for festive lighting and home decoration.', '399.00', 'photo-1602874801007-bd458bb1b8b6', True),
    ('Lotus Incense Holder', 'Pooja & Spiritual Products', 'A decorative incense holder with a lotus-inspired form for a prayer space.', '599.00', 'photo-1603006905003-be475563bc59', False),
    ('Carved Wooden Temple Shelf', 'Pooja & Spiritual Products', 'A compact wall-mounted shelf for a small home mandir or prayer corner.', '2799.00', 'photo-1600210492486-724fe5c67fb0', False),
    ('Sandalwood & Rose Agarbatti Set', 'Pooja & Spiritual Products', 'A fragrant incense assortment for quiet reflection and everyday rituals.', '299.00', 'photo-1603006905003-be475563bc59', False),
]


class Command(BaseCommand):
    help = 'Add the IndoShupi sample catalog without replacing existing products'

    def handle(self, *args, **options):
        created_count = 0
        for name, category, description, price, photo_id, featured in PRODUCTS:
            image_url = (
                f'https://images.unsplash.com/{photo_id}'
                '?auto=format&fit=crop&w=1000&q=85'
            )
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'category': category,
                    'description': description,
                    'price': price,
                    'image': image_url,
                    'featured': featured,
                    'stock': 20,
                },
            )
            if not created and product.image != image_url:
                product.image = image_url
                product.save(update_fields=['image'])
            created_count += int(created)
        self.stdout.write(self.style.SUCCESS(
            f'IndoShupi catalog ready: {created_count} new products added '
            f'({Product.objects.count()} total products).'
        ))
