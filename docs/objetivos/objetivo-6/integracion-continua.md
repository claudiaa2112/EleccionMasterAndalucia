# Elección de los sistemas de integración continua

Los tests de la HU001 se tienen que pasar solos cada vez que se sube un cambio, y el resultado
se tiene que ver en GitHub junto a ese cambio. Se pasan en dos sistemas distintos:

- Uno pasa los tests dentro de la imagen del proyecto, `claudiaa2112/eleccionmasterandalucia`,
  que lleva la versión estable de Python.
- Otro los pasa con la versión de Python que está en desarrollo.

Antes de mirar ningún sistema fijo lo que tiene que cumplir y cómo voy a elegir entre los que
lo cumplan. Un sistema que no cumpla algún requisito queda fuera y no lo mido.

## Requisitos

1. **El resultado se publica en GitHub en cada push como *check run***, porque el guion pide
   usar la Checks API para que el resultado aparezca en GitHub y lo puedan comprobar los tests
   de la asignatura. Un *status* del commit no usa la Checks API. Lo compruebo en su
   documentación o, si no lo deja claro, en un commit de un repositorio público que lo use.
2. **Es gratis para repositorios públicos** sin dar una tarjeta, sin pedirlo a su soporte y sin
   poner máquinas propias. Lo compruebo en su página de precios.
3. **Puede hacer al menos uno de los dos trabajos**: ejecutar los pasos dentro de la imagen del
   proyecto o instalar una versión de Python que todavía está en desarrollo.

## Criterio de elección

Entre los que cumplen los requisitos elijo el que antes da el resultado, porque hasta que
aparece en GitHub no sé si el cambio ha roto algo. Primero elijo el sistema que usa la imagen
del proyecto, porque la versión estable es la que hay que probar siempre, y después, entre los
demás, el que prueba la versión de desarrollo.

Si los intervalos de media ± desviación de dos sistemas se solapan, la diferencia puede ser
casualidad y los considero empatados. En ese caso elijo el de menor media.

## Cómo se mide

- Todos los sistemas ejecutan la imagen del proyecto con la carpeta del repositorio montada en
  `/app/test`, que lanza `poe test`. Así lo único que cambia es el sistema.
- El tiempo lo saco de GitHub, la misma fuente para todos: la diferencia entre el `started_at`
  y el `completed_at` de su *check run*.
- Configuro todos en la rama `medir-ci`, que no se fusiona, y relanzo el mismo commit 10 veces
  en cada uno, todos seguidos en cada ronda, para que se midan casi en el mismo momento.
- Con las 10 medidas calculo la media y la desviación típica de la muestra.
