from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pizza.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    desc = db.Column(db.String(255))
    image = db.Column(db.String(100))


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


@app.route("/")
def home():
    menu = MenuItem.query.all()
    return render_template("index.html", menu=menu)


with app.app_context():
    db.create_all()
    seed_menu()


if __name__ == "__main__":
    app.run(debug=True, port=5050)