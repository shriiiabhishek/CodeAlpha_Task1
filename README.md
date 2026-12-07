# IndoShupi

IndoShupi is a Django-based, Indian-inspired multi-category shopping storefront. It combines an existing SQLite-backed store with a curated catalog, customer accounts, shopping cart, checkout, order history, wishlists, and product reviews.

## Features

- Product catalog across electronics, fashion, home, grocery, books, travel, fitness, gardening, pets, gaming, and other categories.
- Product search, category filtering, and sorting by price, popularity, and newest.
- Product detail pages with stock information and customer ratings and reviews.
- Session-based shopping cart and wishlist.
- Customer registration, sign-in, checkout, and order history.
- Django admin for managing products, reviews, and orders.
- Responsive layouts, reduced-motion-aware animations, and product imagery served from Unsplash.

## Technologies

- Python 3.13
- Django 5.2
- SQLite
- HTML and CSS
- Gunicorn and WhiteNoise for deployment

## Project structure

```text
.
├── manage.py
├── requirements.txt
├── storefront/                 # Django settings and project URLs
├── shop/                       # Store app, models, views, forms, tests
│   ├── management/commands/    # Catalog seed command
│   ├── migrations/             # Database schema history
│   └── templates/shop/         # Storefront pages
├── static/css/style.css        # Storefront styles
└── Dockerfile                  # Container deployment setup
```

## Installation

Use Python 3.13 (or another version supported by Django 5.2) and create a virtual environment from the project directory.

### Windows PowerShell

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS or Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Environment configuration

The project reads `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, and `DJANGO_ALLOWED_HOSTS` from the process environment. `.env.example` documents the variables; the project does not automatically load `.env` files.

For local development, Django defaults to debug mode and local allowed hosts. Before deploying, set a unique secret key and configure debug mode and allowed hosts in the hosting environment:

```powershell
$env:DJANGO_DEBUG = 'False'
$env:DJANGO_SECRET_KEY = '<set-a-unique-secret-in-your-environment>'
$env:DJANGO_ALLOWED_HOSTS = 'your-domain.example'
```

Do not commit `.env` files or real secret values.

## SQLite database

Django uses `db.sqlite3` in the project root. Create or update the schema with migrations:

```powershell
python manage.py migrate
```

The development database is intentionally excluded from source control because it can contain account credentials, customer contact details, orders, and active sessions. A fresh local database can be populated with the sample catalog:

```powershell
python manage.py seed_store
```

The seed command is safe to rerun. It adds missing sample products and does not reset existing product stock.

## Django admin

Create a local administrator account when needed:

```powershell
python manage.py createsuperuser
```

Start the development server and open `http://127.0.0.1:8000/admin/`. Use credentials created in your own environment; no passwords or account details are stored in this documentation.

## Run the development server

```powershell
python manage.py runserver 127.0.0.1:8000
```

Run the app tests with:

```powershell
python manage.py test shop
```

## Screenshots

Screenshots are not included yet. Add approved screenshots here when available:

- Home page: _Screenshot to be added._
- Product detail and reviews: _Screenshot to be added._
- Cart and checkout: _Screenshot to be added._

## GitHub project

- Repository: https://github.com/shriiiabhishek/CodeAlpha_Task1
- Default branch: `main`

## Future improvements

- Add payment and shipping provider integrations.
- Add explicit sale pricing and coupon support.
- Add persistent, account-linked wishlists.
- Add local image storage and product image galleries.
- Add review moderation and more automated end-to-end coverage.
