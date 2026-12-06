# Shared Docker environment for the Click JSON error protocol task.
# Pinned to the exact Click base commit required by the task.

FROM python:3.12-slim

LABEL org.opencontainers.image.title="VeriMinds click-json-error-protocol"
LABEL org.veriminds.repository="https://github.com/pallets/click"
LABEL org.veriminds.base-commit="08b803cf32ceb2ae6a772c62d5da42757a897d44"
LABEL org.veriminds.licence="BSD-3-Clause"

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends git less ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Clone the pinned repository and verify the exact 40-character base commit.
RUN git clone https://github.com/pallets/click.git /app \
    && cd /app \
    && git checkout --detach 08b803cf32ceb2ae6a772c62d5da42757a897d44 \
    && test "$(git rev-parse HEAD)" = "08b803cf32ceb2ae6a772c62d5da42757a897d44"

WORKDIR /app

# Install Click in editable mode so agent edits are picked up by the tests.
RUN python -m pip install --upgrade pip \
    && python -m pip install -e . pytest==8.4.1

CMD ["bash"]
