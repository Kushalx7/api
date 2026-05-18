from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Kushal dada")

# 1. Define Data Validation Schemas using Type Hints
class Product(BaseModel):
    id: int
    name: str
    price: float

class ProductCreate(BaseModel):
    name: str
    price: float

# 2. In-Memory Database Mock
products = [
    {"id": 1, "name": "Mechanical Keyboard", "price": 99.99},
    {"id": 2, "name": "Wireless Mouse", "price": 49.99}
]

# CRUD 1: GET
@app.get("/products", response_model=List[Product])
async def get_products():
    return products

# CRUD 2: POST
@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
async def create_product(product_in: ProductCreate):
    new_product = {
        "id": len(products) + 1,
        "name": product_in.name,
        "price": product_in.price
    }
    products.append(new_product)
    return new_product

# CRUD 3: PUT
@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: int, product_in: ProductCreate):
    for product in products:
        if product["id"] == product_id:
            product["name"] = product_in.name
            product["price"] = product_in.price
            return product
            
    raise HTTPException(status_code=404, detail="Product not found")

# CRUD 4: DELETE
@app.delete("/products/{product_id}")
async def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": f"Product {product_id} successfully deleted"}
            
    raise HTTPException(status_code=404, detail="Product not found")