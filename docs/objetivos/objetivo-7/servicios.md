# Elección del registro de actividad y de la configuración

Quiero que la lógica deje constancia de lo que pasa cuando lee las páginas del DUA y cuando
responde una consulta. También quiero poder cambiar cuánto detalle registra sin tocar el código,
y que varias copias de la lógica puedan compartir esa configuración. Para eso elijo tres cosas:
una biblioteca de registro, una forma de leer la configuración del entorno y un servidor de
configuración remota con su cliente de Python.

## Registro de actividad

1. **Se instala y funciona con la versión estable y con la de desarrollo de Python**, que son
   las dos que pruebo en la integración continua. Lo compruebo instalándola con uv en las dos.
2. **Me deja crear un registro propio, con su nivel y su destino, y pasárselo a la clase que lo
   usa**, sin configurar nada común a todo el programa. Así cada test le da el suyo a la
   convocatoria y comprueba lo que se ha registrado sin mezclarse con lo de otros tests. Lo
   compruebo creando dos en el mismo programa, uno de `INFO` y otro de `ERROR`, cada uno
   escribiendo en su sitio.

## Configuración

1. **Se instala y funciona con la versión estable y con la de desarrollo de Python**, igual que
   el registro.
2. **Lee el valor actual de la variable cada vez que lo pido**, sin tener que volver a crear la
   configuración, para que un cambio en el entorno se note sin reiniciar nada. Lo compruebo
   leyendo la variable, cambiándola y volviendo a leerla, usando la biblioteca como dice su
   documentación.

## Servidor de configuración remota

1. **Tiene una licencia aprobada por la OSI**, para poder usarlo sin restricciones. Lo miro en el
   fichero de licencia de su repositorio.
2. **Tiene un cliente de Python que se instala y funciona con las dos versiones.**
3. **El cliente me deja poner un tiempo máximo de espera**, para que si el servidor no contesta
   la lógica siga con la configuración de su entorno. Lo compruebo con una dirección que no
   contesta.

## Criterio de elección

En las tres elijo la que menos tiempo añade cada vez que se ejecuta la lógica. Como la lógica
registra pocos mensajes y lee la configuración una sola vez, lo que más pesa es cargar la
biblioteca. Por eso mido lo siguiente:

- **Registro**: importo la biblioteca, creo el registro y registro los dos mensajes de una
  ejecución, el de la lectura de las páginas y el de la consulta.
- **Configuración**: importo la biblioteca y leo el nivel de la variable de entorno.
- **Servidor**: importo el cliente, me conecto y leo el nivel, con el servidor arrancado en un
  contenedor en mi ordenador.

Si los intervalos de media ± desviación de dos se solapan, la diferencia puede ser casualidad y
las considero empatadas. Entonces elijo la de menor desviación, igual que en la integración
continua, porque tarda casi siempre lo mismo.

## Cómo lo mido

- Ejecuto cada programa dentro de la imagen del proyecto, que lleva la versión estable de
  Python, con la biblioteca instalada en su entorno. Así lo único que cambia es la biblioteca.
- Lo ejecuto 10 veces seguidas y mido cuánto tarda cada vez de principio a fin.
- Con esas 10 medidas calculo la media y la desviación típica de la muestra.

## Candidatas

Busco en [awesome-python](https://github.com/vinta/awesome-python), en PyPI y en el
[tema de servicios](https://github.com/JJ/curso-tdd/blob/master/temas/servicios.md) de la
asignatura. Cumplen los requisitos:

- **Registro**: logging, structlog, tinystructlog, logfire, logly y logxide. Las dos últimas no
  se instalan en la imagen del proyecto, porque no publican paquete para Alpine y al compilarlas
  falla, así que no las puedo medir ni usar.
- **Configuración**: `os.environ`, python-decouple, environs, prettyconf, django-environ y
  everett.
- **Servidor**: ZooKeeper con kazoo y etcd con etcd3gw. Consul, que también nombra el tema, usa
  la licencia BSL desde la versión 1.17
  ([licencia](https://github.com/hashicorp/consul/blob/main/LICENSE)), que no está aprobada por
  la OSI.

## Medidas

Los programas y la orden con los que mido están en el commit
[`fde27b2`](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/fde27b2) de la rama
[`medir-servicios`](https://github.com/claudiaa2112/EleccionMasterAndalucia/tree/medir-servicios).

Instalo cada biblioteca en el entorno de la imagen con `uv pip install --compile-bytecode`, para
que no cuente compilarla. Los tiempos salen altos porque la imagen no trae compilada la
biblioteca estándar de Python y el usuario de los tests no puede guardarla, así que se compila
en cada ejecución. Esto les pasa a todas por igual.

- **Registro**: logging 558,9 ± 24,3 ms, tinystructlog 706,2 ± 58,4 ms, structlog
  1688,7 ± 180,5 ms y logfire 3379,1 ± 264,2 ms.
- **Configuración**: `os.environ` 56,5 ± 5,2 ms, python-decouple 467,3 ± 52,9 ms,
  django-environ 704,2 ± 21,9 ms, prettyconf 806,2 ± 84,5 ms, environs 1427,4 ± 108,8 ms y
  everett 1437,3 ± 211,0 ms.
- **Servidor**: ZooKeeper con kazoo 1087,0 ± 80,2 ms y etcd con etcd3gw 2465,9 ± 454,8 ms.

## Elección

En los tres casos el intervalo de la más rápida no se solapa con el de la siguiente, así que no
hay empate:

- **Registro: logging**, de 534,6 a 583,2 ms, frente a tinystructlog, de 647,8 a 764,6 ms.
- **Configuración: `os.environ`**, de 51,3 a 61,7 ms, frente a python-decouple, de 414,4 a
  520,2 ms.
- **Servidor: ZooKeeper con kazoo**, de 1006,8 a 1167,2 ms, frente a etcd con etcd3gw, de
  2011,1 a 2920,7 ms.
