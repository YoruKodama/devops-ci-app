FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt && useradd --uid 10001 --create-home app
COPY app ./app
USER 10001:10001
EXPOSE 8004
CMD ["gunicorn", "--bind", "0.0.0.0:8004", "--workers", "2", "app.app:app"]
