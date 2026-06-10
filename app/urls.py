from flask import Blueprint, jsonify, request
from app.models import Product
from datetime import datetime

scan_bp = Blueprint('scan_bp', __name__)

@scan_bp.route("/scan_product", methods=["POST"])
def scan_product():
    """
    Simulate barcode scanning and return product details.
    """
    data = request.get_json()
    barcode = (data.get("barcode") or "").strip()

    if not barcode:
        return jsonify({"ok": False, "error": "No barcode provided"}), 400

    # Lookup product in the database
    product = Product.query.filter_by(barcode=barcode).first()

    if not product:
        return jsonify({"ok": False, "error": "Product not found"}), 404

    return jsonify({
        "ok": True,
        "barcode": barcode,
        "product": {
            "name": product.name,
            "price": float(product.price),
            "category": product.category,
            "stock": product.stock,
            "unit": product.unit,
            "date_added": product.date_added.strftime("%Y-%m-%d"),
        },
    }), 200
