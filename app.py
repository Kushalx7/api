from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

# Sample database
products = [
    {"id": 1, "name": "Mechanical Keyboard", "price": 99.99},
    {"id": 2, "name": "Wireless Mouse", "price": 49.99},
    {"id": 3, "name": "Gaming Headset", "price": 79.99}
]

# 1. GET /products
@app.route('/products', methods=['GET'])
def get_products():
    """
    Fetch all products from inventory
    ---
    tags:
      - Products Management
    responses:
      200:
        description: A list of all available products inside the system memory.
    """
    return jsonify(products), 200

# 2. POST /products
@app.route('/products', methods=['POST'])
def create_product():
    """
    Add a new product to inventory
    ---
    tags:
      - Products Management
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: Gaming Monitor
            price:
              type: number
              example: 299.99
    responses:
      201:
        description: Product created successfully
      400:
        description: Bad Request, name and price are required
    """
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

# 3. PUT /products/<id>
@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """
    Update an existing product's fields fully
    ---
    tags:
      - Products Management
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
        description: The unique numeric ID of the product to update.
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: Pro Mechanical Keyboard
            price:
              type: number
              example: 119.99
    responses:
      200:
        description: Product updated successfully
      404:
        description: Product not found
    """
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

# 4. DELETE /products/<id>
@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """
    Permanently delete a specific product
    ---
    tags:
      - Products Management
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
        description: The unique numeric ID of the product to remove.
    responses:
      200:
        description: Product deleted successfully
      404:
        description: Product not found
    """
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return jsonify({"message": f"Product {product_id} deleted successfully"}), 200
            
    return jsonify({"error": "Product not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)