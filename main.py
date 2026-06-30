from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title='API Update thông tin sản phẩm',
    description='API Update thông tin sản phẩm',
    version='1.0.0'
)

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str = Field(..., min_length=3)
    price: int = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    
@app.put("/products/{product_id}")
def product_update_by_id(product_id: int, product: ProductUpdate):
    current_product = None
    
    for item in products:
        if item["id"] == product_id:
            current_product = item
            break
        
    if current_product is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sản phẩm"
        )
        
    for item in products:
        if item["id"] != product_id and item["code"] == product.code:
            raise HTTPException(
                status_code=400,
                detail="Mã sản phẩm đã tồn tại"
            )
            
    current_product["code"] = product.code
    current_product["name"] = product.name
    current_product["price"] = product.price
    current_product["stock"] = product.stock
    
    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": current_product
    }
