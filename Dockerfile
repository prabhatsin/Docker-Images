
# 1. Base Image
FROM python:3.12-slim

# 2. Working Directory
WORKDIR /app

# 3. Copy project files
COPY . .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirement.txt

# 5. Expose port
EXPOSE 8000

# 6. Start the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]