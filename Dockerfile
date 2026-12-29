FROM python:alpine

ENV HOME=/home/eleccionmaster \
    PATH=/home/eleccionmaster/.local/bin:$PATH \
    UV_NO_CACHE=1 \
    UV_FROZEN=1

RUN adduser -D eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

COPY pyproject.toml uv.lock ./

RUN wget -qO- https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh \
    && uv tool install poethepoet \
    && poe install

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
