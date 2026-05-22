import simplejson as json
from flask import Blueprint, jsonify, render_template, request

from app.database import db
from app.models import Order, Product

main = Blueprint("main", __name__)


def get_client_ip():
    xff = request.headers.get("X-Forwarded-For")
    if xff:
        return xff
    return request.remote_addr


@main.route("/")
def index():
    products = Product.query.all()
    client_ip = get_client_ip()
    return render_template("index.html", products=products, client_ip=client_ip)


@main.route("/order/<int:product_id>", methods=["POST"])
def order(product_id):
    product = Product.query.get_or_404(product_id)
    client_ip = get_client_ip()

    order = Order(product_id=product_id, user_ip=client_ip)
    db.session.add(order)
    db.session.commit()

    return jsonify(
        {"message": "Order placed!", "product": product.name, "your_ip": client_ip}
    )


@main.route("/orders")
def orders():
    all_orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template("orders.html", orders=all_orders)
