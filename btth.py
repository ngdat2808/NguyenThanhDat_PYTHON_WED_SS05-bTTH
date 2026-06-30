from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate):
    new_id = 1
    if products:
        new_id = products[-1]["id"] + 1

    new_product = {
        "id": new_id,
        "name": product_in.name,
        "price": product_in.price
    }
    products.append(new_product)
    return new_product


@app.get("/products")
def get_all_products():
    return products


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    product_to_delete = None
    for product in products:
        if product["id"] == product_id:
            product_to_delete = product
            break

    if product_to_delete is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    products.remove(product_to_delete)
    return {"message": "Xóa sản phẩm thành công"}
