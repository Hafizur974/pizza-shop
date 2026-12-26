# Pizza Shop 🍕

A full-stack pizza ordering web app built with Python and Flask. Customers can browse the menu, add items to a cart and place orders. The shop owner can log in to an admin panel to see orders, track sales and manage the menu.

**Live demo:** https://pizza-shop-q6it.onrender.com/

## Features

### Customers
- Browse the menu with photos, descriptions and prices
- Filter by category (Pizza, Sides, Drinks)
- Shopping cart with quantity controls and live total
- Checkout with name, phone, pickup or delivery, and payment method
- Printable order receipt

### Admin
- Secure login (hashed passwords)
- Dashboard with today's revenue, today's orders, total revenue and total orders
- Full list of orders with receipt view
- Manage menu: add, edit and delete items

## Tech stack

- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Hosting:** Render (gunicorn)

## Run locally

1. Install [Python 3](https://www.python.org/downloads/)
2. Clone the repository:
   ```
   git clone https://github.com/Hafizur974/pizza-shop.git
   cd pizza-shop
   ```
3. Create a virtual environment and install dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Set the admin password and secret key (PowerShell):
   ```
   $env:ADMIN_PASSWORD="choose-a-strong-password"
   $env:SECRET_KEY="a-long-random-string"
   ```
5. Start the app:
   ```
   python app.py
   ```
6. [admin panel:] (https://pizza-shop-q6it.onrender.com/admin), username `admin` password `ChangeMe123`)

## Project structure

```
PizzaShop/
├── app.py              # Flask app, database models and routes
├── requirements.txt
├── templates/          # HTML pages (menu, checkout, receipt, admin, login)
└── static/
    ├── style.css
    ├── app.js          # Cart and filter logic
    └── images/         # Menu photos
```

## Environment variables

| Variable | Description |
|---|---|
| `ADMIN_PASSWORD` | Password for the admin user |
| `SECRET_KEY` | Secret used to sign login sessions |
| `PORT` | Server port (set automatically on Render) |

## Notes

- This is a learning project. The "Card" payment option is only a label, no real payment is processed.
- The SQLite database may reset on the free Render plan.

## What I learned

- Git and GitHub
- Flask routes, templates and forms
- SQLite with SQLAlchemy
- Login, sessions and password hashing
- Deploying a web app to Render

## Author

[@Hafizur974](https://github.com/Hafizur974)

