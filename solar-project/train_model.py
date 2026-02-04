import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# 1. Đọc dữ liệu
df = pd.read_csv('solar_data.csv')

# 2. Chia Features (X) và Label (y)
X = df[['buc_xa', 'nhiet_do', 'dien_ap', 'dong_dien']]
y = df['label']

# 3. Chia tập train/test (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Khởi tạo và train model (Dùng Random Forest cho độ chính xác cao)
model = RandomForestClassifier(n_estimators=100)
print("Đang train model...")
model.fit(X_train, y_train)

# 5. Đánh giá model
y_pred = model.predict(X_test)
print("Kết quả đánh giá:")
print(classification_report(y_test, y_pred))

# 6. Lưu model
joblib.dump(model, 'solar_model.pkl')
print("Đã lưu model vào file solar_model.pkl")