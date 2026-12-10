FROM cgr.dev/chainguard/python:latest-dev

USER root

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/bin/uv

RUN apk add --no-cache make

ENV UV_PROJECT_ENVIRONMENT=/opt/entorno UV_NO_CACHE=1

RUN adduser -D pruebas \
    && mkdir /opt/entorno \
    && chown pruebas /opt/entorno

COPY pyproject.toml uv.lock /opt/proyecto/

USER pruebas
RUN uv sync --frozen --project /opt/proyecto

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["make", "test"]
