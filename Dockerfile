# Use Python's lightweight image
FROM python:3.10-slim

# Job Directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the code
COPY . .

# Command to start the server
# Cloud Run automatically passes the $PORT variable
CMD exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8080}