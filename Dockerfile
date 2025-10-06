#Base python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy dependency file and install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the code
COPY . .

ENV PYTHONUNBUFFERED=TRUE

# Expose port for MLflow UI
EXPOSE 5000

CMD ["python", "main.py"]
