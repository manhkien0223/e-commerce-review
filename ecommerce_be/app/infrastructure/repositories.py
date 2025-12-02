from sqlalchemy.orm import Session
from app.domain.models import Product

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_products(self):
        # Tương đương: SELECT * FROM products   
        return self.db.query(Product).all()
        
    # Hàm này dùng để tạo data giả lập (mock data) cho lần chạy đầu
    # def create_dummy_data(self):
    #     if self.db.query(Product).count() == 0:
    #         dummy = [
    #             Product(name="Laptop Gaming", price=1500.0, description="Mạnh mẽ"),
    #             Product(name="Chuột không dây", price=20.0, description="Tiện lợi"),
    #             Product(name="Bàn phím cơ", price=50.0, description="Gõ sướng tay")
    #         ]
    #         self.db.add_all(dummy)
    #         self.db.commit()
    
    def create_product(self, product_data):
        # 1. Tạo object Product từ dữ liệu đầu vào
        new_product = Product(
            name = product_data.name,
            price = product_data.price,
            description = product_data.description,
            
        )
        # 2. Thêm vào session
        self.db.add(new_product)
        
        # 3. Commit dùng để lưu vào db
        self.db.commit()
        
        # 4. Refresh để lấy lại thông tin
        # (ví dụ: ID vừa được DB tự tạo)
        self.db.refresh(new_product)
        
        return new_product  