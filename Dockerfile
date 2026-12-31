# Start from a small official Python image
FROM python:3.12-slim

# Work inside /app in the container
WORKDIR /app

# Install the libraries first so Docker can reuse this step on later builds
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY app.py .

# Do not run the app as the administrator (root) user
RUN useradd --no-create-home appuser
USER appuser

EXPOSE 5000

CMD ["gunicorn", "--preload", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]
