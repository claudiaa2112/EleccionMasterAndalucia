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
- Tamaño: lo que ocupa la imagen construida con el proyecto, que es lo que hay que
  descargar cada vez que se usa. Decide entre las que cumplen el criterio de Python.
- Que funcione: los tests pasan con el comando de la entrega, con el usuario 1001 y la
  carpeta del proyecto montada en solo lectura.

## Opciones

Cinco de las que salen en la búsqueda se descartan sin probarlas. Debian slim y Ubuntu
pueden instalar Python con su gestor de paquetes, pero la versión que traen no es la última
estable. La de Python de Bitnami trae Python 3.14 y la de Microsoft, Python 3.15.2. Ninguna
cumple el criterio de Python. Wolfi no se prueba aparte, porque la imagen de Python de
Chainguard es Wolfi con Python.

Las otras cuatro se construyen con el proyecto y se miden en GitHub Actions
([Dockerfiles](https://github.com/claudiaa2112/EleccionMasterAndalucia/tree/220b502/docs/objetivos/objetivo-5/candidatas),
[workflow](https://github.com/claudiaa2112/EleccionMasterAndalucia/blob/220b502/.github/workflows/medir.yml),
[ejecución](https://github.com/claudiaa2112/EleccionMasterAndalucia/actions/runs/49273551151)). Todas traen Python 3.15.3 y pasan los tests.
La imagen construida ocupa 39,6 MB con python:alpine, 73,5 MB con python:slim, 84,6 MB con
la de uv sobre Debian slim y 276,3 MB con la de Python de Chainguard, en su variante -dev,
porque la normal no trae shell. Se midieron con Make; con poethepoet, la imagen elegida
ocupa 40,6 MB.

## Elección

Las cuatro traen la última versión estable de Python, la 3.15.3, y pasan los tests, así que
decide lo que se descarga de la imagen construida. La de Python con Alpine es la que menos
ocupa, con 39,6 MB, casi la mitad que la siguiente, la de Python slim, con 73,5 MB; además
es la que menos tarda en descargarse. Que use musl en vez de glibc no da problemas, porque
el proyecto no tiene dependencias que haya que compilar. Trae pip, que los tests no usan,
porque las dependencias las instala uv. Por eso elijo python:alpine, con uv copiado de su
imagen oficial y Make instalado con apk.
