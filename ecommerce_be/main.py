from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.presentation import product_api

# Tạo bảng trong database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ecommerce Simulation")

# --- CẤU HÌNH CORS (Cho phép React truy cập) ---
origins = [
    "http://localhost:5173",  # Địa chỉ của React App
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# -----------------------------------------------

# Đăng ký router
app.include_router(product_api.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Hệ thống E-commerce đã sẵn sàng!"}