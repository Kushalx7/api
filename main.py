from fastapi import FastAPI, HTTPException, status, Path
from pydantic import BaseModel, Field
from typing import List


app = FastAPI(
    title="Kushal dada",
    description="A fully documented, production-grade inventory management system.",
    version="1.0.0"
)

# 1. Define Data Validation Schemas with OpenAPI Field Metadata
class Product(BaseModel):
    id: int = Field(..., description="The unique database identifier")
    name: str = Field(..., description="Commercial name of the product", example="Mechanical Keyboard")
    price: float = Field(..., description="Retail price in USD", example=99.99)

class ProductCreate(BaseModel):
    # Added string length constraints and positive price enforcement
    name: str = Field(..., min_length=2, max_length=50, description="Product name (2-50 characters)", example="Wireless Mouse")
    price: float = Field(..., gt=0, description="The price must be a positive number greater than 0", example=49.99)

# 2. In-Memory Database Mock
products = [
    {"id": 1, "name": "Mechanical Keyboard", "price": 99.99},
    {"id": 2, "name": "Wireless Mouse", "price": 49.99}
]

# CRUD 1: GET
@app.get("/products", response_model=List[Product], tags=["Inventory Operations"])
async def get_products():
    """
    ### Fetch All Products
    Retrieves a complete list of items currently sitting inside the active database memory records.
    """
    return products

# CRUD 2: POST
@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED, tags=["Inventory Operations"])
async def create_product(product_in: ProductCreate):
    """
    ### Add New Product
    Validates the incoming payload data types and schema constraints before generating an ID and saving the item.
    """
    new_product = {
        "id": len(products) + 1,
        "name": product_in.name,
        "price": product_in.price
    }
    products.append(new_product)
    return new_product

# CRUD 3: PUT
@app.put("/products/{product_id}", response_model=Product, tags=["Inventory Operations"])
async def update_product(
    product_id: int = Path(..., description="The ID of the item you want to modify", gt=0),
    product_in: ProductCreate = None
):
    """
    ### Update a Product
    Finds a targeted product via its path parameter ID and overrides its values with the fresh data payload.
    """
    for product in products:
        if product["id"] == product_id:
            product["name"] = product_in.name
            product["price"] = product_in.price
            return product
            
    # Professional, explicit error management output format
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"Product with ID {product_id} was not found in our warehouse records."
    )

# CRUD 4: DELETE
@app.delete("/products/{product_id}", tags=["Inventory Operations"])
async def delete_product(product_id: int = Path(..., description="The unique ID of the item to permanently drop", gt=0)):
    """
    ### Delete a Product
    Permanently erases an active inventory entry using its explicit matching identifier number.
    """
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": f"Product {product_id} successfully deleted"}
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"Product with ID {product_id} cannot be deleted because it does not exist."
    )