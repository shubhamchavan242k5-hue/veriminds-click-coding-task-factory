FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN git init . \
    && git remote add origin https://github.com/pallets/click.git \
    && git fetch --depth 1 origin 08b803cf32ceb2ae6a772c62d5da42757a897d44 \
    && git checkout FETCH_HEAD

RUN python -m pip install --upgrade pip \
    && pip install -e . \
    && pip install pytest pytest-timeout

RUN mkdir -p /app/tests /logs/verifier

# Harbor/pytest evaluation copies the feature test into /app/tests before running.
# Keep /tests as a stable copy of the original test layout.
RUN cp -a /app/tests/. /tests/

WORKDIR /app
