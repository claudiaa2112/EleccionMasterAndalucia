FROM ghcr.io/astral-sh/uv:debian-slim

ENV HOME=/home/eleccionmaster \
    PATH=/home/eleccionmaster/.local/bin:$PATH \
    UV_NO_CACHE=1 \
    UV_TOOL_BIN_DIR=/home/eleccionmaster/.local/bin

RUN useradd -m eleccionmaster \
    && chmod 755 /home/eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

COPY pyproject.toml uv.lock ./

RUN uv tool install poethepoet \
    && poe install

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
