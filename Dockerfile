FROM python:alpine

ENV UV_PROJECT_ENVIRONMENT=/opt/entorno UV_NO_CACHE=1 UV_FROZEN=1 PATH=/home/pruebas/.local/bin:$PATH

RUN adduser -D pruebas \
    && mkdir /opt/entorno \
    && chown pruebas /opt/entorno

COPY pyproject.toml uv.lock /opt/proyecto/

USER pruebas
RUN wget -qO- https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh \
    && uv tool install poethepoet \
    && poe -C /opt/proyecto install

ENV UV_NO_SYNC=1

WORKDIR /app/test
ENTRYPOINT ["poe", "test"]
