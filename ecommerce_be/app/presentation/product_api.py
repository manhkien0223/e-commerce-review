from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.use_cases.product_service import  ProductService
from app.domain.schemas import ProductCreate, ProductResponse

router = APIRouter()

@router.get("/products")
def read_products(db: Session = Depends(get_db)):
    # Dependency Injection: API gọi Service, Service gọi Repository
    service = ProductService(db)
    
    # Tạo data mẫu nếu chưa có (chỉ để test)
    # service.init_data()
    
    return service.get_product_list()

@router.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.create_product(product)