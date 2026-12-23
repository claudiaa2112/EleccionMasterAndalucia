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
casualidad y los considero empatados. En ese caso elijo el de menor desviación, porque tarda
casi siempre lo mismo y así sé cuándo voy a tener el resultado.

## Cómo se mide

- Todos los sistemas ejecutan la imagen del proyecto con la carpeta del repositorio montada en
  `/app/test`, que lanza `poe test`. Así lo único que cambia es el sistema.
- El tiempo lo saco de GitHub, la misma fuente para todos: la diferencia entre el `started_at`
  y el `completed_at` de su *check run*.
- Configuro todos en la rama `medir-ci`, que no se fusiona, y relanzo el mismo commit 10 veces
  en cada uno, todos seguidos en cada ronda, para que se midan casi en el mismo momento.
- Con las 10 medidas calculo la media y la desviación típica de la muestra.

## Sistemas examinados

Cumplen los requisitos y los mido:

- **GitHub Actions**. Publica un *check run* por cada trabajo, como se ve en el
  [commit de medida](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/ea873ec). Es
  gratis en repositorios públicos ([facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions))
  y puede ejecutar los pasos dentro de una imagen ([contenedores](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/run-jobs-in-a-container)).
- **CircleCI**. Por defecto publica un *status*, pero con la app
  [CircleCI Checks](https://github.com/apps/circleci-checks) publica un *check run*, como se ve
  en el mismo commit. Su plan gratuito da créditos para repositorios públicos
  ([créditos](https://circleci.com/docs/guides/plans-pricing/credits/)) y su ejecutor `docker`
  ejecuta los pasos dentro de la imagen ([ejecutor docker](https://circleci.com/docs/guides/execute/using-docker/)).

Descartados:

- **Semaphore, AppVeyor y Buildkite**: publican un *status* y no un *check run*, como se ve en
  [este commit](https://github.com/checkstyle/checkstyle/commit/69d1b09f5747515773dc83fc03ebc4dfb1909702)
  de un proyecto que usa los tres. No cumplen el requisito 1.
- **Travis CI**: pide validar una tarjeta incluso para el plan de prueba
  ([FAQ de facturación](https://docs.travis-ci.com/user/billing-faq/)). No cumple el requisito 2.
- **Azure Pipelines**: ya no deja crear proyectos públicos, y para usar sus máquinas gratis hay
  que vincular una suscripción de Azure ([trabajos gratuitos](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs)).
  No cumple el requisito 2.

## Medidas

Relancé 10 veces el commit
[`ea873ec`](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/ea873ec) de la rama
[`medir-ci`](https://github.com/claudiaa2112/EleccionMasterAndalucia/tree/medir-ci). Las 20
ejecuciones pasaron los tests. Segundos de cada ronda:

- **GitHub Actions**: 11, 12, 14, 11, 10, 13, 12, 13, 10 y 15. Media 12,1 ± 1,7 s.
- **CircleCI**: 9, 7, 9, 38, 8, 9, 13, 26, 30 y 19. Media 16,8 ± 11,0 s.

## Elección

Los intervalos se solapan, porque el de GitHub Actions (10,4 a 13,8 s) está dentro del de
CircleCI (5,8 a 27,8 s), así que están empatados y elijo el de menor desviación, GitHub Actions
(1,7 s frente a 11,0 s). Esta regla de desempate la cambié después de medir: antes elegía el de
menor media, que es el mismo que sin empate, así que mirar si se solapaban no servía para nada.
Con las dos reglas sale GitHub Actions:

- **GitHub Actions pasa los tests dentro de la imagen del proyecto**, con la versión estable.
- **CircleCI los pasa con la versión de desarrollo.**

## Versiones de Python

Python no tiene versiones LTS: cada versión recibe correcciones de errores y, después, solo de
seguridad ([estado de las versiones](https://devguide.python.org/versions/)). Pruebo dos, cada una
en un solo sistema para no comprobar lo mismo dos veces:

- **La estable**, en GitHub Actions. En cada push construye la imagen del proyecto, que parte
  de `python:alpine` sin fijar la versión, pasa los tests dentro de ella y, en `main`, la
  publica. Así los tests se pasan siempre con la imagen de ese push y con la última estable,
  también cuando sale una versión de corrección. Es también la mínima que pide
  `pyproject.toml`, porque el proyecto es nuevo y no hay nadie que lo use con versiones
  anteriores.
- **La de desarrollo**, en CircleCI, para saber con tiempo si cambia algo que use la lógica.
  Es la más nueva que puede instalar uv, sin escribir el número. Entre que sale una estable y
  la primera versión de la siguiente, las dos coinciden durante unos días. Su *check run* se
  llama `version-desarrollo`, así que si falla solo ese, el fallo es de Python y no de la
  lógica.
