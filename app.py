from flask import Flask, jsonify, request

app = Flask(__name__)

#sample database
products =[
    {"id": 1, "name": "Mechanical Keyboard", "price": 99.99},
    {"id": 2, "name": "Wireless Mouse", "price": 49.99},
    {"id": 3, "name": "Gaming Headset", "price": 79.99}
]

# GET /products
@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products), 200

# POST /products
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()

  # Manual Data Validation
    if 'name' not in data or 'price' not in data:
     return jsonify({"error": "Bad Request, name and price are required"}), 400

    new_product = {
     "id": len(products) + 1,
     "name": data['name'],
     "price": float(data['price'])
     }
    products.append(new_product)
    return jsonify(new_product), 201

#put/products
@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    
    # Find the product by its ID
    for product in products:
        if product["id"] == product_id:
            # Update the fields
            product["name"] = data.get("name", product["name"])
            product["price"] = float(data.get("price", product["price"]))
            return jsonify(product), 200 # 200 OK for successful update
            
    # If ID doesn't exist, return 404
    return jsonify({"error": "Product not found"}), 404

#delete/products
@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return jsonify({"message": f"Product {product_id} deleted successfully"}), 200
            
    return jsonify({"error": "Product not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)