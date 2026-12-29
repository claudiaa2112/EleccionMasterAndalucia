FROM cgr.dev/chainguard/wolfi-base

ENV HOME=/home/eleccionmaster \
    PATH=/home/eleccionmaster/.local/bin:$PATH \
    UV_NO_CACHE=1

RUN apk add --no-cache curl \
    && adduser -D eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

COPY pyproject.toml uv.lock ./

RUN curl -LsSf https://astral.sh/uv/install.sh | sh \
    && uv tool install poethepoet \
    && poe install

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
