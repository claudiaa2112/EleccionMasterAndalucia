FROM python:alpine

RUN adduser -D eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

ENV PATH=/home/eleccionmaster/.local/bin:$PATH

COPY pyproject.toml uv.lock ./

RUN wget -qO- https://astral.sh/uv/install.sh | sh \
    && uv tool install poethepoet \
    && poe install

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
