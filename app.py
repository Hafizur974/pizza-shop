from flask import Flask, render_template

app = Flask(__name__)

menu = [
    {"id": 1, "name": "Margherita", "price": 8.00, "category": "Pizza",
     "desc": "Tomato, fresh mozzarella, basil", "image": "margherita.jpg"},
    {"id": 2, "name": "Pepperoni", "price": 10.00, "category": "Pizza",
     "desc": "Spicy pepperoni, mozzarella, tomato sauce", "image": "pepperoni.jpg"},
    {"id": 3, "name": "BBQ Chicken", "price": 11.50, "category": "Pizza",
     "desc": "Grilled chicken, BBQ sauce, red onion", "image": "bbq-chicken.jpg"},
    {"id": 4, "name": "Veggie Supreme", "price": 9.50, "category": "Pizza",
     "desc": "Peppers, olives, mushrooms, sweet corn", "image": "veggie.jpg"},
    {"id": 5, "name": "Garlic Bread", "price": 3.50, "category": "Sides",
     "desc": "Toasted with garlic butter and herbs", "image": "garlic-bread.jpg"},
    {"id": 6, "name": "French Fries", "price": 3.00, "category": "Sides",
     "desc": "Crispy golden fries, lightly salted", "image": "fries.jpg"},
    {"id": 7, "name": "Chicken Wings", "price": 5.50, "category": "Sides",
     "desc": "Six pieces, smoky hot glaze", "image": "wings.jpg"},
    {"id": 8, "name": "Coke", "price": 1.50, "category": "Drinks",
     "desc": "330 ml chilled can", "image": "coke.jpg"},
    {"id": 9, "name": "Orange Juice", "price": 2.00, "category": "Drinks",
     "desc": "Freshly squeezed, no sugar added", "image": "orange-juice.jpg"},
]


@app.route("/")
def home():
    return render_template("index.html", menu=menu)


if __name__ == "__main__":
    app.run(debug=True, port=5050)