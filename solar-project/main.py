from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# --- Cấu hình CORS (Quan trọng để Web gọi được API) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Trong production nên thay "*" bằng domain cụ thể của frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Load Model ---
# Lưu ý: File .pkl phải nằm cùng thư mục
try:
    model = joblib.load('solar_model.pkl')
    print("Đã load model thành công!")
except Exception as e:
    print(f"Lỗi load model: {e}")

# --- Định nghĩa dữ liệu đầu vào ---
class SolarInput(BaseModel):
    buc_xa: float      # W/m2
    nhiet_do: float    # độ C
    dien_ap: float     # V
    dong_dien: float   # A

@app.get("/")
def home():
    return {"message": "Solar Fault Detection API is running!"}

@app.post("/predict")
def predict(data: SolarInput):
    # Tạo DataFrame từ dữ liệu gửi lên (để khớp với lúc train)
    # Thứ tự cột phải GIỐNG HỆT lúc train
    input_df = pd.DataFrame([[
        data.buc_xa, 
        data.nhiet_do, 
        data.dien_ap, 
        data.dong_dien
    ]], columns=['buc_xa', 'nhiet_do', 'dien_ap', 'dong_dien'])
    
    # Dự đoán
    prediction = model.predict(input_df)[0]
    
    # Trả về kết quả
    return {"ket_qua_du_doan": prediction}