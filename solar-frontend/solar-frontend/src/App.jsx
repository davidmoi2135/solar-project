import { useState } from 'react';
import './App.css';

function App() {
  // State lưu dữ liệu nhập vào
  const [formData, setFormData] = useState({
    buc_xa: '',
    nhiet_do: '',
    dien_ap: '',
    dong_dien: ''
  });

  // State lưu kết quả và trạng thái loading
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // Link API (Hiện tại là Local, sau này đổi thành IP AWS)
  const API_URL = "http://127.0.0.1:8000/predict";

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setResult(null);

    try {
      // Chuyển dữ liệu sang dạng số (float)
      const payload = {
        buc_xa: parseFloat(formData.buc_xa),
        nhiet_do: parseFloat(formData.nhiet_do),
        dien_ap: parseFloat(formData.dien_ap),
        dong_dien: parseFloat(formData.dong_dien)
      };

      const response = await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        throw new Error('Lỗi kết nối tới server!');
      }

      const data = await response.json();
      setResult(data.ket_qua_du_doan);
    } catch (err) {
      setError("Không thể kết nối tới Backend. Bạn đã chạy server Python chưa?");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  // Hàm helper để hiển thị kết quả đẹp hơn
  const getResultDisplay = (label) => {
    switch(label) {
      case 'binh_thuong': 
        return { text: "✅ Hoạt động Bình Thường", color: "#2ecc71" }; // Màu xanh
      case 'bui_ban': 
        return { text: "⚠️ Cảnh báo: Bụi bẩn", color: "#f1c40f" }; // Màu vàng
      case 'che_khuat': 
        return { text: "☁️ Cảnh báo: Bị che khuất", color: "#e67e22" }; // Màu cam
      case 'loi_thiet_bi': 
        return { text: "❌ Nguy hiểm: Lỗi thiết bị!", color: "#e74c3c" }; // Màu đỏ
      default: 
        return { text: label, color: "#333" };
    }
  };

  return (
    <div className="container">
      <h1>☀️ Giám sát Pin Mặt Trời ☀️</h1>
      
      <div className="card">
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Bức xạ (W/m²)</label>
            <input 
              type="number" step="0.1" name="buc_xa" 
              placeholder="VD: 900.5" required 
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label>Nhiệt độ (°C)</label>
            <input 
              type="number" step="0.1" name="nhiet_do" 
              placeholder="VD: 32.5" required 
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label>Điện áp (V)</label>
            <input 
              type="number" step="0.1" name="dien_ap" 
              placeholder="VD: 39.2" required 
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label>Dòng điện (A)</label>
            <input 
              type="number" step="0.1" name="dong_dien" 
              placeholder="VD: 8.5" required 
              onChange={handleChange}
            />
          </div>

          <button type="submit" disabled={loading}>
            {loading ? "Đang phân tích..." : "🔍 Kiểm tra trạng thái"}
          </button>
        </form>

        {error && <p className="error">{error}</p>}

        {result && (
          <div className="result-box" style={{ backgroundColor: getResultDisplay(result).color + '20', borderColor: getResultDisplay(result).color }}>
            <h2 style={{ color: getResultDisplay(result).color }}>
              {getResultDisplay(result).text}
            </h2>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;