import json
import os
from datetime import datetime
from functools import wraps

from flask import (Flask, render_template, request, redirect,
                   url_for, abort, session, flash)
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pizza.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-key-later")

db = SQLAlchemy(app)


class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    desc = db.Column(db.String(255))
    image = db.Column(db.String(100))


class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(30), nullable=False)
    address = db.Column(db.String(255))
    order_type = db.Column(db.String(20), nullable=False)
    payment_method = db.Column(db.String(20), nullable=False)
    total = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    items = db.relationship("OrderItem", backref="order", cascade="all, delete-orphan")


class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("order.id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    qty = db.Column(db.Integer, nullable=False)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


def seed_menu():
    if MenuItem.query.count() > 0:
        return
    items = [
        ("Margherita", 8.00, "Pizza", "Tomato, fresh mozzarella, basil", "margherita.jpg"),
        ("Pepperoni", 10.00, "Pizza", "Spicy pepperoni, mozzarella, tomato sauce", "pepperoni.jpg"),
        ("BBQ Chicken", 11.50, "Pizza", "Grilled chicken, BBQ sauce, red onion", "bbq-chicken.jpg"),
        ("Veggie Supreme", 9.50, "Pizza", "Peppers, olives, mushrooms, sweet corn", "veggie.jpg"),
        ("Garlic Bread", 3.50, "Sides", "Toasted with garlic butter and herbs", "garlic-bread.jpg"),
        ("French Fries", 3.00, "Sides", "Crispy golden fries, lightly salted", "fries.jpg"),
        ("Chicken Wings", 5.50, "Sides", "Six pieces, smoky hot glaze", "wings.jpg"),
        ("Coke", 1.50, "Drinks", "330 ml chilled can", "coke.jpg"),
        ("Orange Juice", 2.00, "Drinks", "Freshly squeezed, no sugar added", "orange-juice.jpg"),
    ]
    for name, price, category, desc, image in items:
        db.session.add(MenuItem(name=name, price=price, category=category, desc=desc, image=image))
    db.session.commit()


def create_admin():
    if User.query.count() > 0:
        return
    password = os.environ.get("ADMIN_PASSWORD", "ChangeMe123")
    db.session.add(User(username="admin", password_hash=generate_password_hash(password)))
    db.session.commit()


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


@app.route("/")
def home():
    menu = MenuItem.query.all()
    return render_template("index.html", menu=menu)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if request.method == "GET":
        return render_template("checkout.html")

    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()
    order_type = request.form.get("order_type", "Pickup")
    payment = request.form.get("payment", "Cash")
    cart_json = request.form.get("cart", "[]")

    try:
        cart = json.loads(cart_json)
    except ValueError:
        cart = []

    if not name or not phone or not cart:
        return render_template("checkout.html", error="Please fill in your name and phone, and add items to your cart.")
    if order_type == "Delivery" and not address:
        return render_template("checkout.html", error="Please enter a delivery address.")

    order = Order(customer_name=name, phone=phone, address=address,
                  order_type=order_type, payment_method=payment, total=0)
    total = 0
    for entry in cart:
        item = db.session.get(MenuItem, int(entry.get("id", 0)))
        qty = int(entry.get("qty", 0))
        if item is None or qty <= 0:
            continue
        total += item.price * qty
        order.items.append(OrderItem(name=item.name, price=item.price, qty=qty))

    if not order.items:
        return render_template("checkout.html", error="Your cart is empty.")

    order.total = total
    db.session.add(order)
    db.session.commit()
    return redirect(url_for("receipt", order_id=order.id))


@app.route("/receipt/<int:order_id>")
def receipt(order_id):
    order = db.session.get(Order, order_id)
    if order is None:
        abort(404)
    return render_template("receipt.html", order=order)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            session["user_id"] = user.id
            return redirect(url_for("admin"))
        flash("Wrong username or password.")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/admin")
@login_required
def admin():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    today = datetime.now().date()
    todays = [o for o in orders if o.created_at.date() == today]
    stats = {
        "today_revenue": sum(o.total for o in todays),
        "today_orders": len(todays),
        "all_revenue": sum(o.total for o in orders),
        "all_orders": len(orders),
    }
    return render_template("admin.html", orders=orders, stats=stats)

@app.route("/admin/menu")
@login_required
def admin_menu():
    items = MenuItem.query.order_by(MenuItem.category, MenuItem.name).all()
    return render_template("admin_menu.html", items=items, edit_item=None)


@app.route("/admin/menu/add", methods=["POST"])
@login_required
def admin_menu_add():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "").strip()
    desc = request.form.get("desc", "").strip()
    image = request.form.get("image", "").strip()
    try:
        price = float(request.form.get("price", ""))
    except ValueError:
        price = -1
    if not name or not category or price < 0:
        flash("Please enter a valid name, category and price.")
        return redirect(url_for("admin_menu"))
    db.session.add(MenuItem(name=name, price=price, category=category, desc=desc, image=image))
    db.session.commit()
    flash(f"Added {name}.")
    return redirect(url_for("admin_menu"))


@app.route("/admin/menu/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def admin_menu_edit(item_id):
    item = db.session.get(MenuItem, item_id)
    if item is None:
        abort(404)
    if request.method == "POST":
        try:
            price = float(request.form.get("price", ""))
        except ValueError:
            price = -1
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        if not name or not category or price < 0:
            flash("Please enter a valid name, category and price.")
            return redirect(url_for("admin_menu_edit", item_id=item_id))
        item.name = name
        item.category = category
        item.price = price
        item.desc = request.form.get("desc", "").strip()
        item.image = request.form.get("image", "").strip()
        db.session.commit()
        flash(f"Updated {item.name}.")
        return redirect(url_for("admin_menu"))
    items = MenuItem.query.order_by(MenuItem.category, MenuItem.name).all()
    return render_template("admin_menu.html", items=items, edit_item=item)


@app.route("/admin/menu/<int:item_id>/delete", methods=["POST"])
@login_required
def admin_menu_delete(item_id):
    item = db.session.get(MenuItem, item_id)
    if item is not None:
        db.session.delete(item)
        db.session.commit()
        flash("Item deleted.")
    return redirect(url_for("admin_menu"))


with app.app_context():
    db.create_all()
    seed_menu()
    create_admin()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5050))
    app.run(host="0.0.0.0", port=port)