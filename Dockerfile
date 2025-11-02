FROM python:3.11-slim

# Prevent Python from writing .pyc files and from buffering stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Optional: minimal system deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency file first (for better build caching)
COPY requirements.txt /app/

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all source code into the image
COPY . /app

# Expose Django port
EXPOSE 8000

# ---- THIS IS THE MISSING PART ----
# Run the Django dev server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
