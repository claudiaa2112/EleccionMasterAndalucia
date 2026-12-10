FROM ghcr.io/astral-sh/uv:debian-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends make \
    && rm -rf /var/lib/apt/lists/*

ENV UV_PROJECT_ENVIRONMENT=/opt/entorno UV_PYTHON_INSTALL_DIR=/opt/python UV_NO_CACHE=1

RUN useradd pruebas \
    && mkdir /opt/entorno /opt/python \
    && chown pruebas /opt/entorno /opt/python

COPY pyproject.toml uv.lock /opt/proyecto/

USER pruebas
RUN uv sync --frozen --project /opt/proyecto

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["make", "test"]
