FROM python:3.11-slim

ARG CLICK_BASE_COMMIT=08b803cf32ceb2ae6a772c62d5da42757a897d44

RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN git clone https://github.com/pallets/click.git /app \
    && git -C /app checkout --detach "${CLICK_BASE_COMMIT}" \
    && python -m pip install --no-cache-dir -e /app pytest==8.4.1