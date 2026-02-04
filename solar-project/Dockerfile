# Dùng python slim cho nhẹ
FROM python:3.9-slim

WORKDIR /app

# Copy file cài đặt trước để tận dụng cache
COPY requirements.txt .

# Cài thư viện
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ code và model vào
COPY . .

# Mở port 8000
EXPOSE 8000

# Chạy server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]