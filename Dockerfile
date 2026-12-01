# Stage 1: Build dependencies into isolated virtual environment
FROM python:3.12-slim AS builder

WORKDIR /build
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Minimal production runtime image
FROM python:3.12-slim

WORKDIR /app

RUN useradd -m -u 10001 appuser
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY app/ ./app/
RUN chown -R appuser:appuser /app

USER 10001
EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app.app:app"]
