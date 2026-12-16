FROM python:alpine

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

ENV UV_PROJECT_ENVIRONMENT=/opt/entorno UV_NO_CACHE=1 UV_FROZEN=1 PATH=/home/pruebas/.local/bin:$PATH

RUN adduser -D pruebas \
    && mkdir /opt/entorno \
    && chown pruebas /opt/entorno

COPY pyproject.toml uv.lock /opt/proyecto/

USER pruebas
RUN uv tool install poethepoet \
    && poe -C /opt/proyecto install

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
