# Imagen base del contenedor

Hacía falta un entorno igual para todos en el que ejecutar los tests
([issue #44](https://github.com/claudiaa2112/EleccionMasterAndalucia/issues/44)).

## Búsqueda de opciones

Se buscan en Docker Hub, con «python», entre las imágenes oficiales y las de editores
verificados; en la documentación de uv, que publica imágenes con uv y Python; y entre
sistemas mínimos (Debian, Ubuntu, Wolfi) en los que uv instala Python. Entran las que traen
o pueden instalar la última versión publicada de Python sin fijarla en la etiqueta, y se han
actualizado en el último mes (búsqueda del 7 de diciembre de 2026).

## Criterios

- Python: trae la última versión publicada de Python, o uv la instala, sin fijar ninguna
  versión.
- Mantenimiento: la imagen está en su última versión y recibe parches de seguridad.
- Lo que trae: solo lo necesario para pasar los tests. Se mide sobre la imagen ya
  construida, con todo lo que hay que añadirle: lo que ocupa y cuántos paquetes del sistema
  trae.
- Que funcione: los tests pasan con el comando de la entrega, con el usuario 1001 y la
  carpeta del proyecto montada en solo lectura.

No se tiene en cuenta lo que tarda en construirse, porque se construye una vez y se usa
muchas.

## Opciones

Cuatro de las que salen en la búsqueda se descartan sin probarlas. La imagen oficial de
Python con Alpine usa musl en vez de glibc, y su propia
[página en Docker Hub](https://hub.docker.com/_/python) avisa de que eso puede dar
problemas. Debian slim y Ubuntu no traen Python, y para tenerlo hay que añadirles uv, que es
justo lo que hace la imagen de uv sobre Debian slim. Wolfi tampoco trae Python, y la imagen
de Python de Chainguard es Wolfi con Python.

Las otras tres se construyen con todo lo necesario para pasar los tests (uv, Make y el
entorno del proyecto) y se mide la imagen resultante.

- python:slim, la oficial de Python sobre Debian slim, a la que hay que añadir uv, copiado
  de su imagen oficial, y Make: trae Python 3.15.3 y la imagen construida ocupa 281 MB, con
  89 paquetes del sistema. Los 29 tests pasan con el comando de la entrega
  ([captura](capturas/python-slim.png)).
- ghcr.io/astral-sh/uv:trixie-slim, la de uv sobre Debian slim, que no trae Python: hay
  que añadir Make, y uv instala Python. Instala Python 3.15.2, una versión por detrás de la
  última publicada, y la imagen construida ocupa 339 MB, con 79 paquetes del sistema. Los
  29 tests pasan con el comando de la entrega ([captura](capturas/uv-python.png)).
- cgr.dev/chainguard/python:latest-dev, la de Chainguard sobre Wolfi, a la que hay que
  añadir uv, copiado de su imagen oficial, y Make. Se usa la variante -dev porque la normal
  no trae shell, y sin él no se puede usar Make. Trae Python 3.15.2, una versión por detrás
  de la última publicada, y la imagen construida ocupa 1,01 GB, con 80 paquetes del
  sistema. Los 29 tests pasan con el comando de la entrega
  ([captura](capturas/chainguard-python.png)).

## Elección

Las tres traen Python 3.15.2, se mantienen al día y pasan los tests. La de Chainguard trae
menos paquetes, pero su variante -dev, la única con shell, ocupa 944 MB, mucho más que las
otras dos. La oficial de Python slim y la de uv traen los mismos paquetes, y lo único que
añade la de uv es uv, que el proyecto necesita igualmente para instalar sus dependencias y
ejecutar los tests. Por eso elijo ghcr.io/astral-sh/uv:python3.15-trixie-slim.
