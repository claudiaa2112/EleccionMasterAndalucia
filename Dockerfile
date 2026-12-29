FROM cgr.dev/chainguard/python:latest-dev

ENV HOME=/home/eleccionmaster \
    PATH=/home/eleccionmaster/.local/bin:$PATH \
    UV_NO_CACHE=1

USER root
RUN adduser -D eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

COPY pyproject.toml uv.lock ./

RUN wget -qO- https://astral.sh/uv/install.sh | sh \
    && uv tool install poethepoet \
    && poe install

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
