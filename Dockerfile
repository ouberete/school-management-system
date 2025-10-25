FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Install Python dependencies
COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend source code
COPY backend/ /app/

# Command to run the Gunicorn server
CMD ["gunicorn", "school_management_backend.wsgi:application", "--bind", "0.0.0.0:8000"]
