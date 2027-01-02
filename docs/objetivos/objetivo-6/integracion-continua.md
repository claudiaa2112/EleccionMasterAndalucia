# Elección de los sistemas de integración continua

Los tests de la HU001 se tienen que pasar solos cada vez que se sube un cambio, y el resultado
se tiene que ver en GitHub junto a ese cambio. Se pasan en tres sistemas, cada uno con una
versión de Python: uno dentro de la imagen del proyecto, que lleva la estable, otro con la
versión que está en desarrollo y otro con la mínima que pide el proyecto.

Antes de mirar ningún sistema fijo lo que tiene que cumplir y cómo voy a elegir entre los que
lo cumplan. Un sistema que no cumpla algún requisito queda fuera y no lo mido.

## Requisitos

1. **El resultado se publica en GitHub en cada push como *check run***, porque el guion pide
   usar la Checks API para que lo puedan comprobar los tests de la asignatura. Un *status* del
   commit no usa la Checks API. Lo compruebo en su documentación o en un commit que lo use.
2. **Es gratis para repositorios públicos** sin dar una tarjeta ni poner máquinas propias. Lo
   compruebo en su página de precios.
3. **Puede hacer al menos uno de los trabajos**: ejecutar los pasos dentro de la imagen del
   proyecto o instalar una versión concreta de Python.

## Criterio de elección

Elijo el que antes da el resultado, porque hasta que aparece en GitHub no sé si el cambio ha
roto algo. Voy por orden: primero el sistema de la imagen, porque la estable es la que hay que
probar siempre; después, entre los demás, el de la versión de desarrollo, porque avisa antes de
que un cambio de Python rompa la lógica, y por último el de la mínima.

Si los intervalos de media ± desviación de dos sistemas se solapan, la diferencia puede ser
casualidad y los considero empatados. En ese caso elijo el de menor desviación, porque tarda
casi siempre lo mismo y así sé cuándo voy a tener el resultado.

## Cómo se mide

- Cada sistema hace los trabajos que puede: pasar los tests en la imagen y pasarlos con la 3.11
  y la 3.16, que en todos instala uv igual. En las versiones cuenta la que acaba la última.
- El tiempo va desde el push, que GitHub guarda en la
  [actividad del repositorio](https://docs.github.com/en/rest/repos/repos#list-repository-activities),
  hasta que termina el *check run*, la misma fuente para todos.
- Los configuro en la rama `medir-ci`, que no se fusiona, y hago 10 push, uno cada 10 minutos.
  Con las 10 medidas calculo la media y la desviación típica de la muestra.

## Sistemas examinados

Cumplen los requisitos y los mido:

- **GitHub Actions**. Publica un *check run* por cada trabajo, es gratis en repositorios
  públicos ([facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions))
  y puede usar una imagen ([contenedores](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/run-jobs-in-a-container)).
- **CircleCI**. Publica un *check run* con la app [CircleCI Checks](https://github.com/apps/circleci-checks),
  da créditos gratis ([créditos](https://circleci.com/docs/guides/plans-pricing/credits/)) y su
  ejecutor `docker` ejecuta los pasos dentro de la imagen.
- **Buildkite**. Publica un *check run* si se le pide con `github_check`
  ([notificaciones](https://buildkite.com/docs/pipelines/configure/notify)) y tiene un plan
  gratuito con máquinas Linux ([precios](https://buildkite.com/pricing/)).
- **Codemagic**. Publica un *check run* por cada flujo y da minutos gratis en macOS
  ([precios](https://docs.codemagic.io/billing/pricing/)). Esas máquinas no pueden usar la
  imagen, así que solo lo mido con las versiones.

Descartados:

- **Semaphore y AppVeyor**: publican un *status*, como se ve en
  [este commit](https://github.com/checkstyle/checkstyle/commit/69d1b09f5747515773dc83fc03ebc4dfb1909702).
  No cumplen el requisito 1.
- **Travis CI** pide validar una tarjeta ([FAQ de facturación](https://docs.travis-ci.com/user/billing-faq/)),
  **Azure Pipelines** una suscripción de Azure ([trabajos gratuitos](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs))
  y **GitLab CI/CD** es de pago con un repositorio de GitHub ([integración](https://docs.gitlab.com/ci/ci_cd_for_external_repos/github_integration/)).
  No cumplen el requisito 2.

## Medidas

Hice los 10 push de [`b9ca8aa`](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/b9ca8aa)
a [`6491bcf`](https://github.com/claudiaa2112/EleccionMasterAndalucia/commit/6491bcf) y todas
las ejecuciones pasaron los tests. Media ± desviación en segundos:

- **Imagen**: CircleCI 11,8 ± 2,3; GitHub Actions 17,3 ± 4,7; Buildkite 19,0 ± 2,6.
- **Versiones**: CircleCI 12,0 ± 3,6; GitHub Actions 16,9 ± 7,4; Buildkite 19,4 ± 1,5;
  Codemagic 248,4 ± 174,0.

## Elección

- **La imagen va a CircleCI**, el más rápido. Su intervalo se solapa con el de GitHub Actions,
  pero tiene menor desviación (2,3 s frente a 4,7 s).
- **La versión de desarrollo va a Buildkite.** De los que quedan, GitHub Actions y Buildkite se
  solapan, y Buildkite tiene menor desviación (1,5 s frente a 7,4 s).
- **La mínima va a GitHub Actions**, que es mucho más rápido que Codemagic.

## Versiones de Python

Python no tiene versiones LTS: cada versión recibe correcciones de errores y, después, solo de
seguridad ([estado de las versiones](https://devguide.python.org/versions/)). Pruebo tres, cada
una en un solo sistema para no comprobar lo mismo dos veces:

- **La mínima**, en GitHub Actions. Es la 3.11, la más antigua que todavía recibe parches de
  seguridad. El workflow la lee de `pyproject.toml` para no escribirla dos veces y la instala
  con [setup-python](https://github.com/actions/setup-python). Su *check run* es `version-minima`.
- **La estable**, en CircleCI con la imagen, que parte de `python:alpine` sin fijar la versión.
- **La de desarrollo**, en Buildkite, instalada con [uv](https://docs.astral.sh/uv/concepts/python-versions/).
  Cuando pase a ser la estable, se cambia por la siguiente. Su *check run* es
  `version-desarrollo`, así que si falla solo ese, el fallo es de Python y no de la lógica.
