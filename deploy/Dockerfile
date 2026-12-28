FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8080 APP_ENV=production
CMD gunicorn --bind 0.0.0.0:$PORT wsgi:app
