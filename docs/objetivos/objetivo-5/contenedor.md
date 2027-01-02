# Imagen base del contenedor

Hacía falta un entorno igual para todos en el que ejecutar los tests
([issue #44](https://github.com/claudiaa2112/EleccionMasterAndalucia/issues/44)).

## Búsqueda de opciones

Busco en Docker Hub, con «python», entre las imágenes oficiales y las de editores
verificados; en la documentación de uv, que publica imágenes con uv y Python; y entre
sistemas en los que uv puede instalar Python. Entran las que traen o pueden instalar la
última versión estable de Python sin fijar en la etiqueta ni esa versión ni la del sistema
operativo, y se han actualizado en el último mes (búsqueda del 29 de diciembre de 2026).

## Criterios

- Python: la imagen construida tiene la última versión estable de Python, sin fijar
  ninguna versión. La que no la tiene se descarta.
- Tamaño: lo que ocupa la imagen construida con el proyecto. Decide entre las que cumplen
  el criterio de Python.

## Opciones

Cada una la construyo con el mismo Dockerfile, cambiando solo lo que necesita su sistema
para crear el usuario y descargar uv. En las que no traen Python, lo instala uv. Con todas
pasan los tests. Esto es lo que ocupa la imagen construida y el Python que trae:

- [python:alpine](https://hub.docker.com/_/python) ([250ca3d](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/250ca3d)): 40,8 MB, Python 3.15.3.
- [wolfi-base](https://images.chainguard.dev/directory/image/wolfi-base/overview) ([d96258e](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/d96258e)): 71,8 MB, Python 3.15.3.
- [python:slim](https://hub.docker.com/_/python) ([bb21851](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/bb21851)): 77,9 MB, Python 3.15.3.
- [uv sobre Debian slim](https://docs.astral.sh/uv/guides/integration/docker/) ([de2c3f9](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/de2c3f9)): 86,3 MB, Python 3.15.3.
- [debian:stable-slim](https://hub.docker.com/_/debian) ([4a6a9c4](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/4a6a9c4)): 90,6 MB, Python 3.15.3.
- [ubuntu](https://hub.docker.com/_/ubuntu) ([aa2719e](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/aa2719e)): 106,0 MB, Python 3.15.3.
- [Python de Chainguard](https://images.chainguard.dev/directory/image/python/overview), en su
  variante -dev porque la normal no trae shell ([4418952](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/4418952)): 277,1 MB, Python 3.15.2.

## Elección

Photon ([6b58970](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/6b58970)) no entra en la lista porque su etiqueta latest no se actualiza desde octubre.

La de Chainguard trae Python 3.15.2, que no es la última versión estable, así que queda
fuera. Entre las demás decide el tamaño, y elijo python:alpine, que ocupa casi la mitad que
la siguiente. Usa musl en vez de glibc, que no da problemas porque el proyecto no tiene
dependencias que haya que compilar.
