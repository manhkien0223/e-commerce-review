from sqlalchemy.orm import Session
from app.infrastructure.repositories import ProductRepository

class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def get_product_list(self):
        # Tại đây có thể thêm logic (ví dụ: chỉ lấy sản phẩm đang active)
        return self.repository.get_all_products()
    
    # Khởi tạo dữ liệu giả cho lần chạy đầu tiên
    # def init_data(self):
    #     self.repository.create_dummy_data()

    def create_product(self, product_data):
        return self.repository.create_product(product_data)