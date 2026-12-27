"""Restaurant Menu and Order Calculator - a Flask mini project by Chinmaya SD."""
from flask import Flask, render_template, request

app = Flask(__name__)

# Item name -> price in rupees
MENU = {"Idli": 40, "Masala Dosa": 80, "Veg Biryani": 150, "Coffee": 30}
MAX_QTY = 20


@app.route("/")
def index():
    """Home page with the order form (GET)."""
    return render_template("index.html", menu=MENU, max_qty=MAX_QTY)


@app.route("/menu")
def menu():
    """Show the menu and prices (GET)."""
    return render_template("menu.html", menu=MENU)


@app.route("/about")
def about():
    """Explain what the app does (GET)."""
    return render_template("about.html")


def show_error(message):
    """Show the form again with a friendly error message."""
    return render_template("index.html", menu=MENU, max_qty=MAX_QTY,
                           error=message), 400


@app.route("/order", methods=["POST"])
def order():
    """Read the form, validate it and calculate the bill (POST)."""
    name = request.form.get("name", "").strip()
    if not name:
        return show_error("Please enter your name.")

    items = []
    for item, price in MENU.items():
        text = request.form.get(item, "").strip() or "0"
        try:
            qty = int(text)
        except ValueError:
            return show_error(f"Quantity for {item} must be a whole number.")
        if qty < 0 or qty > MAX_QTY:
            return show_error(f"Quantity for {item} must be 0 to {MAX_QTY}.")
        if qty > 0:
            items.append((item, qty, price * qty))

    if not items:
        return show_error("Please order at least one item.")

    total = sum(amount for _, _, amount in items)
    return render_template("result.html", name=name, items=items, total=total)


if __name__ == "__main__":
    app.run()
