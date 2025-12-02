from pydantic import BaseModel
from typing import Optional

# Schema dùng để nhận dữ liệu từ người dùng (Input)
class ProductCreate(BaseModel):
    name: str
    price:float
    description: Optional[str] = None
    
# Schema dùng để trả về dữ liệu(Output) - bao gồm cả ID
class ProductResponse(ProductCreate):
    id: int
    class Config:
        from_attributes = True #Giúp chuyển đổi từ SQLAlchemy Model sang Pydantic