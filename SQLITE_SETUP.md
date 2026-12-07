# SQLite setup

The app stores products, users, orders, and sessions in `db.sqlite3` at the project root. Django creates the schema with `python manage.py migrate`.

To move existing data from the previous MySQL database:

1. Export a fixture while the MySQL configuration is still active:

   ```powershell
   python manage.py dumpdata --exclude contenttypes --exclude auth.permission --exclude admin.logentry --exclude sessions --indent 2 --output "$env:TEMP\shop-data.json"
   ```

2. Set `DATABASES['default']` in `storefront/settings.py` to the SQLite backend and remove the MySQL driver setup.
3. Create the SQLite schema and import the fixture:

   ```powershell
   python manage.py migrate
   python manage.py loaddata "$env:TEMP\shop-data.json"
   ```

The fixture can contain customer data and password hashes. Keep it outside the repository and delete it after verifying the imported records. The existing MySQL database is not modified by these steps.
