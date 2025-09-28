# 1. Use official Python image
FROM python:3.11

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy requirements separately for better caching
COPY requirements.txt .
COPY nltk.txt .

# 4. Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 5. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Install NLTK corpora (from nltk.txt)
RUN xargs -a nltk.txt python -m nltk.downloader -d /usr/local/share/nltk_data

# 7. Copy rest of the project files (including data, src, app, etc.)
COPY . .

# 8. Expose the app port
EXPOSE 8000

# 9. Run the FastAPI app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
