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
