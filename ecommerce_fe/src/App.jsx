import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  // state
  const [products, setProducts] = useState([])
  // state loading để hiển thị trạng thái loading
  const [loading, setLoading] = useState(true)
  const fetchProducts = async () => {
    // gọi đến api để lấy dữ liệu
    try {
      const response = await axios.get("http://127.0.0.1:8000/api/v1/products");
      console.log("Lấy dữ liệu thành công!",response.data);
      
      setProducts(response.data);
      setLoading(false);
    } catch(e) {
      console.log(`Đã xảy ra lỗi ${e} trong quá trình kết nối tới server`); 
    }
  }

  // effect
  useEffect(() => {
    fetchProducts()
  },[])
  return (
    <div className="min-h-screen bg-gray-50 py-10 px-4">
      <div className="max-w-6xl mx-auto">
        
        {/* Tiêu đề trang web */}
        <h1 className="text-4xl font-bold text-center text-blue-600 mb-2">
          Cửa Hàng Công Nghệ
        </h1>

        {/* Lưới sản phẩm (Grid System) */}
        {/* Mobile: 1 cột, Tablet: 2 cột, PC: 3 cột */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          
          {/* LOGIC ĐIỀU KIỆN (Conditional Rendering) */}
          {/* Nếu đang loading -> Hiện chữ "Đang tải" */}
          {/* Nếu tải xong -> Hiện danh sách sản phẩm */}
          {loading ? (
            <p className="text-center col-span-3 text-lg text-gray-500 animate-pulse">
              ⏳ Đang tải dữ liệu từ kho...
            </p>
          ) : (
            // VÒNG LẶP (Mapping)
            // Lấy từng sản phẩm trong kho (products) biến hình thành thẻ HTML
            products.map((product) => (
              <div 
                key={product.id} // Bắt buộc phải có key để React quản lý (giống số thứ tự)
                className="bg-white rounded-xl shadow-md overflow-hidden hover:shadow-lg transition-shadow duration-300 border border-gray-100"
              >
                
                {/* Ảnh giả lập (Placeholder) */}
                <div className="h-48 bg-gray-100 flex items-center justify-center text-6xl">
                  {/* Logic nhỏ: Nếu tên có chữ Iphone thì hiện icon điện thoại */}
                  {product.name.includes("Iphone") ? "📱" : "📦"}
                </div>

                {/* Thông tin chi tiết */}
                <div className="p-6">
                  <h2 className="text-xl font-bold text-gray-800 mb-2 truncate">
                    {product.name}
                  </h2>
                  <p className="text-gray-600 text-sm mb-4 h-10 overflow-hidden">
                    {product.description || "Chưa có mô tả chi tiết"}
                  </p>
                  
                  <div className="flex justify-between items-center mt-4">
                    <span className="text-2xl font-bold text-red-500">
                      ${product.price}
                    </span>
                    <button className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg font-medium transition-colors">
                      Mua ngay
                    </button>
                  </div>
                </div>
              </div>
            ))
          )}

        </div>
      </div>
    </div>
  )
}

export default App
