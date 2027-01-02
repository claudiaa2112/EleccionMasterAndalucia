FROM python:alpine

RUN adduser -D eleccionmaster

USER eleccionmaster
WORKDIR /home/eleccionmaster

ENV PATH=/home/eleccionmaster/.venv/bin:/home/eleccionmaster/.local/bin:$PATH \
    UV_PROJECT_ENVIRONMENT=/home/eleccionmaster/.venv

COPY pyproject.toml uv.lock ./

RUN wget -qO- https://astral.sh/uv/install.sh | sh \
    && uv tool install poethepoet \
    && poe install \
    && rm -rf ~/.cache

WORKDIR /app/test
ENTRYPOINT ["poe", "-e", "simple", "test"]
