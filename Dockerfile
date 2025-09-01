# 1. Use a base image with Python
FROM python:3.10

# 2. Set working directory
WORKDIR /app

# 3. Copy files
COPY . .

# 4. Upgrade pip and install dependencies without cache
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# 5. Run the model training script
CMD ["python", "app.py"]

