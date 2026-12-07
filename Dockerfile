# 1. Base image
FROM python:3.15-slim

# 2. Working directory
WORKDIR /app

# 3. Dependencies first (for build cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. The rest of the code
COPY . .

# 5. Document the port
EXPOSE 8080

# 6. Start command (exec form)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]