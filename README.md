# StockKeeper — Inventory Management System (Django + MySQL)

A simple, professional inventory management system built with **HTML/CSS/JS frontend, Python Django backend, MySQL database**.

## Features
- Dashboard: total products, total stock units, low-stock and out-of-stock counts, plus a "needs attention" list
- Add / edit / delete products
- Search products by name or product ID
- Filter by category and stock status
- Stock quantity management (quick +1 / −1 / set-to-zero buttons)
- Product fields: Product ID, Name, Category, Price, Quantity, Description
- Responsive layout with dark sidebar navigation

## Requirements
- Python 3.10+
- MySQL Server 8.x running locally
- pip

## Setup

1. Create the database in MySQL:
   ```sql
   CREATE DATABASE inventory_db CHARACTER SET utf8mb4;
   ```

2. Create a virtual environment and install packages:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   pip install -r requirements.txt
   ```

3. Update database credentials in `inventory_project/settings.py` (DATABASES section) — set your MySQL `USER` and `PASSWORD`.

4. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000 in your browser.

Optional Django admin: create a superuser with `python manage.py createsuperuser`, then visit http://127.0.0.1:8000/admin/.

## Notes
- "Low stock" means quantity is 1–10; "out of stock" means 0 (threshold editable in `inventory/models.py` and `inventory/views.py`).
- Category choices are defined in `inventory/views.py` (CATEGORY_CHOICES) — edit as needed.
- Change `SECRET_KEY` and set `DEBUG = False` before deploying publicly.
