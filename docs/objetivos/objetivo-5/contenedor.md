# Imagen base del contenedor

Hacía falta un entorno igual para todos en el que ejecutar los tests
([issue #44](https://github.com/claudiaa2112/EleccionMasterAndalucia/issues/44)).

## Búsqueda de opciones

Se buscan en Docker Hub, con «python», entre las imágenes oficiales y las de editores
verificados; en Bitnami y en el registro de imágenes de Microsoft; en la documentación de
uv, que publica imágenes con uv y Python; y entre sistemas mínimos (Debian, Ubuntu, Wolfi)
en los que uv instala Python. Entran las que traen o pueden instalar la última versión
estable de Python sin fijar en la etiqueta ni esa versión ni la del sistema operativo, y se
han actualizado en el último mes (búsqueda del 13 de diciembre de 2026).

## Criterios

- Python: la imagen construida tiene la última versión estable de Python, sin fijar
  ninguna versión. La que no la tiene se descarta.
- Lo que se descarga: los MB que hay que descargar de la imagen construida, porque es lo
  que se repite cada vez que se usa. Decide entre las que cumplen el criterio de Python. Se
  mide en una máquina que no tiene ninguna de sus capas, y también se apuntan lo que tarda en
  descargarse y lo que se descarga de la base, para ver cuánto se le añade.
- Que funcione: los tests pasan con el comando de la entrega, con el usuario 1001 y la
  carpeta del proyecto montada en solo lectura.

No se tiene en cuenta lo que tarda en construirse, porque se construye una vez; lo que se
repite cada vez que se usa es descargarla.

## Opciones

Cinco de las que salen en la búsqueda se descartan sin probarlas. Debian slim y Ubuntu no
traen Python, y para tenerlo hay que añadirles uv, que es justo lo que hace la imagen de uv
sobre Debian slim. Wolfi tampoco trae Python, y la imagen de Python de Chainguard es Wolfi
con Python. La de Python de Bitnami trae Python 3.14, y la de Microsoft para contenedores de
desarrollo trae Python 3.15.2 y herramientas de desarrollo que los tests no necesitan, así
que ninguna de las dos cumple el criterio de Python.

Las otras cuatro se construyen con su Dockerfile de la carpeta [candidatas](https://github.com/claudiaa2112/EleccionMasterAndalucia/tree/220b502/docs/objetivos/objetivo-5/candidatas) y se
miden con el workflow [medir.yml](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/.github/workflows/medir.yml) en GitHub Actions
([ejecución](https://github.com/claudiaa2112/EleccionMasterAndalucia/actions/runs/49273551151),
[descargas](capturas/descargas.png)).

- python:slim, la oficial de Python sobre Debian slim, a la que hay que añadir uv, copiado
  de su imagen oficial, y Make ([Dockerfile](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/docs/objetivos/objetivo-5/candidatas/python-slim.Dockerfile)): trae
  Python 3.15.3; se descargan 53,8 MB de la base y 73,5 MB de la imagen construida, que
  tarda 2,19 s de mediana en descargarse. Los 29 tests pasan con el comando de la entrega
  ([captura](capturas/python-slim.png)).
- python:alpine, la oficial de Python sobre Alpine, que usa musl en vez de glibc, a la que
  hay que añadir uv, copiado de su imagen oficial, y Make
  ([Dockerfile](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/docs/objetivos/objetivo-5/candidatas/python-alpine.Dockerfile)): trae Python 3.15.3; se descargan
  20,0 MB de la base y 39,6 MB de la imagen construida, que tarda 1,94 s de mediana en
  descargarse. Los 29 tests pasan con el comando de la entrega
  ([captura](capturas/python-alpine.png)).
- ghcr.io/astral-sh/uv:debian-slim, la de uv sobre Debian slim, que no trae Python: hay
  que añadir Make, y uv instala Python ([Dockerfile](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/docs/objetivos/objetivo-5/candidatas/uv-debian-slim.Dockerfile)).
  Instala Python 3.15.3; se descargan 50,1 MB de la base y 84,6 MB de la imagen construida,
  que tarda 2,46 s de mediana en descargarse. Los 29 tests pasan con el comando de la
  entrega ([captura](capturas/uv-python.png)).
- cgr.dev/chainguard/python:latest-dev, la de Chainguard sobre Wolfi, a la que hay que
  añadir uv, copiado de su imagen oficial, y Make
  ([Dockerfile](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/docs/objetivos/objetivo-5/candidatas/chainguard-python.Dockerfile)). Se usa la variante -dev porque la
  normal no trae shell, y sin él no se puede usar Make. Trae Python 3.15.3; se descargan
  256,5 MB de la base y 276,3 MB de la imagen construida, que tarda 5,79 s de mediana en
  descargarse. Los 29 tests pasan con el comando de la entrega
  ([captura](capturas/chainguard-python.png)).

## Elección

Las cuatro traen la última versión estable de Python, la 3.15.3, y pasan los tests, así que
decide lo que se descarga de la imagen construida. La de Python con Alpine es la que menos
ocupa, con 39,6 MB, casi la mitad que la siguiente, la de Python slim, con 73,5 MB; además
es la que menos tarda en descargarse. Que use musl en vez de glibc no da problemas, porque
el proyecto no tiene dependencias que haya que compilar. Trae pip, que los tests no usan,
porque las dependencias las instala uv. Por eso elijo python:alpine, con uv copiado de su
imagen oficial y Make instalado con apk.
