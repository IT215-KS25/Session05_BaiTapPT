from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products_db = {
    1: {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    2: {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5},
}


class ProductUpdate(BaseModel):
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")

    for pid, p in products_db.items():
        if pid != product_id and p["code"] == product.code:
            raise HTTPException(status_code=400, detail="Product code already exists")

    updated_product = {
        "id": product_id,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock,
    }
    products_db[product_id] = updated_product

    return {
        "status": "success",
        "message": "Cập nhật sản phẩm thành công",
        "data": updated_product
    }