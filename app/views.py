from flask import jsonify, request
from app.models import Product

def scan_product():
    data = request.get_json()
    barcode = (data.get("barcode") or "").strip()

    if not barcode:
        return jsonify({"ok": False, "error": "No barcode provided"}), 400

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
        },
    }), 200