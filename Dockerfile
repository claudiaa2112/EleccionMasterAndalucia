FROM python:slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

RUN apt-get update \
    && apt-get install -y --no-install-recommends make \
    && rm -rf /var/lib/apt/lists/*

ENV UV_PROJECT_ENVIRONMENT=/opt/entorno UV_NO_CACHE=1

RUN useradd pruebas \
    && mkdir /opt/entorno \
    && chown pruebas /opt/entorno

COPY pyproject.toml uv.lock /opt/proyecto/

USER pruebas
RUN uv sync --frozen --project /opt/proyecto

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["make", "test"]
