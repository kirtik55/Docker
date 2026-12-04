# Base Image
FROM python:3.12-slim

# Set Working Directory
WORKDIR /app

# Copy Dependencies
COPY requirements.txt .

# Install Dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy Application Files
COPY . .

# Expose Application Port
EXPOSE 5000

# Start Application
CMD ["python", "app.py"]
