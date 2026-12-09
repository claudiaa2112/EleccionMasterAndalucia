# Imagen base del contenedor

Hacía falta un entorno igual para todos en el que ejecutar los tests
([issue #44](https://github.com/claudiaa2112/EleccionMasterAndalucia/issues/44)).

## Búsqueda de opciones

Se buscan en Docker Hub, con «python», entre las imágenes oficiales y las de editores
verificados; en la documentación de uv, que publica imágenes con uv y Python; y entre
sistemas mínimos (Debian, Ubuntu, Wolfi) en los que uv instala Python. Entran las que traen
o pueden instalar Python 3.15, la última versión publicada, y se han actualizado en el
último mes (búsqueda del 7 de diciembre de 2026).

## Criterios

- Python: trae Python 3.15, o uv lo instala sin añadir nada más.
- Mantenimiento: la imagen está en su última versión y recibe parches de seguridad.
- Lo que trae: solo lo necesario para pasar los tests, contando sus paquetes del sistema.
- Que funcione: los tests pasan con make test, con el usuario 1001 y la carpeta del
  proyecto montada en solo lectura.

No se tiene en cuenta lo que tarda en construirse, porque se construye una vez y se usa
muchas.

## Opciones

Cuatro de las que salen en la búsqueda se descartan sin probarlas. La imagen oficial de
Python con Alpine usa musl en vez de glibc, y su propia
[página en Docker Hub](https://hub.docker.com/_/python) avisa de que eso puede dar
problemas. Debian slim y Ubuntu no traen Python, y para tenerlo hay que añadirles uv, que es
justo lo que hace la imagen de uv sobre Debian slim. Wolfi tampoco trae Python, y la imagen
de Python de Chainguard es Wolfi con Python.

Las otras tres traen Python 3.15. Los tests se lanzan en ellas con python -m unittest,
porque ninguna trae Make; make test se comprueba con la imagen elegida.

- python:3.15-slim, la oficial de Python sobre Debian slim: Python 3.15.2, creada el 24 de
  noviembre de 2026, 184 MB y 88 paquetes del sistema. Los 29 tests pasan con el usuario
  1001 y la carpeta en solo lectura ([captura](capturas/python-slim.png)).
- ghcr.io/astral-sh/uv:python3.15-trixie-slim, la de uv con Python sobre Debian slim:
  Python 3.15.2 y uv 0.13.13, creada el 4 de diciembre de 2026, 251 MB y los mismos 88
  paquetes del sistema que la oficial; lo que ocupa de más es uv. Los 29 tests pasan con el
  usuario 1001 y la carpeta en solo lectura ([captura](capturas/uv-python.png)).
- cgr.dev/chainguard/python:latest-dev, la de Chainguard sobre Wolfi: Python 3.15.2, creada
  el 7 de diciembre de 2026, 944 MB y 80 paquetes del sistema. Se prueba la variante -dev
  porque la normal no trae shell, y sin él no se puede usar Make. Los 29 tests pasan con el
  usuario 1001 y la carpeta en solo lectura ([captura](capturas/chainguard-python.png)).

## Elección

Las tres traen Python 3.15.2, se mantienen al día y pasan los tests. La de Chainguard trae
menos paquetes, pero su variante -dev, la única con shell, ocupa 944 MB, mucho más que las
otras dos. La oficial de Python slim y la de uv traen los mismos paquetes, y lo único que
añade la de uv es uv, que el proyecto necesita igualmente para instalar sus dependencias y
ejecutar los tests. Por eso elijo ghcr.io/astral-sh/uv:python3.15-trixie-slim.
