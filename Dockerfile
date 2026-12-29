FROM debian:stable-slim

ENV HOME=/home/eleccionmaster \
    PATH=/home/eleccionmaster/.local/bin:$PATH \
    UV_NO_CACHE=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m eleccionmaster \
    && chmod 755 /home/eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

COPY pyproject.toml uv.lock ./

RUN curl -LsSf https://astral.sh/uv/install.sh | sh \
    && uv tool install poethepoet \
    && poe install

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
