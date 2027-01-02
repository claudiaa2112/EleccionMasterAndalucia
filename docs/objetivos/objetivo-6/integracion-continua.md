# Elección de los sistemas de integración continua

## Requisitos

Un sistema se tiene en cuenta si:

1. Publica el resultado en GitHub en cada push con la [Checks API](https://docs.github.com/en/rest/checks/runs), para que lo puedan comprobar los tests de la asignatura.
2. Es gratis para repositorios públicos, sin dar una tarjeta ni poner máquinas propias.
3. Puede pasar los tests dentro de la imagen del proyecto o con la versión de Python que se le indique.

## Criterio de elección

Entre los que cumplen se elige el que antes da el resultado, desde el push hasta que está en GitHub, porque hasta entonces no se sabe si el cambio ha roto algo.

Hay dos trabajos: pasar los tests en la imagen del proyecto, que trae la versión estable, y pasarlos con otras versiones. Primero se elige el sistema de la imagen, después el de la versión de desarrollo y al final el de la mínima. Si los intervalos de media ± desviación de dos sistemas se solapan, se consideran empatados y se elige el de menor desviación, porque tarda casi siempre lo mismo.

## Sistemas examinados

Se han buscado en la categoría [Continuous integration](https://github.com/marketplace?category=continuous-integration&type=apps) de GitHub Marketplace y en [awesome-ci](https://github.com/ligurio/awesome-ci).

Cumplen los requisitos:

- [GitHub Actions](https://docs.github.com/en/actions).
- [CircleCI](https://circleci.com/docs/guides/plans-pricing/credits/), que publica con la Checks API si se instala la app [CircleCI Checks](https://github.com/apps/circleci-checks).
- [Buildkite](https://buildkite.com/pricing/), que publica con la Checks API si se [indica en su configuración](https://buildkite.com/docs/pipelines/configure/notify).
- [Codemagic](https://docs.codemagic.io/billing/pricing/), solo para las otras versiones: sus máquinas gratis son macOS y no pueden usar la imagen.

Se descartan:

- Por el primer requisito, Semaphore y AppVeyor: publican el resultado como *status*, como se ve en commits de proyectos que usan [Semaphore](https://github.com/confluentinc/librdkafka/commit/26b39a8e371301f550625b14a8d9f4f7be4c38f4) y [AppVeyor](https://github.com/hhblaze/DBreeze/commit/9cf5f3aa9cee34edff1664b6f14ff46b6ed04adc).
- Por el segundo, [Travis CI](https://docs.travis-ci.com/user/billing-faq/) pide una tarjeta, [Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs) una suscripción de Azure y [GitLab CI/CD](https://docs.gitlab.com/ci/ci_cd_for_external_repos/github_integration/) es de pago para un repositorio de GitHub, y [Jenkins](https://www.jenkins.io/doc/book/installing/) necesita una máquina propia.

## Medidas

Los cuatro se han configurado en la rama [`medir-ci`](https://github.com/claudiaa2112/EleccionMasterAndalucia/tree/medir-ci) y se han medido a la vez con 10 push, uno cada 10 minutos. El tiempo va desde el push, que GitHub guarda en la [actividad del repositorio](https://docs.github.com/en/rest/repos/repos#list-repository-activities), hasta que termina el *check run*. El trabajo de las otras versiones se midió con la 3.11 y la 3.16, instaladas con uv en todos, y su tiempo es el de la última en terminar. Todas las ejecuciones pasaron los tests.

Tests en la imagen del proyecto:

- CircleCI: 11,8 ± 2,3 s
- GitHub Actions: 17,3 ± 4,7 s
- Buildkite: 19,0 ± 2,6 s

Tests con otras versiones de Python:

- CircleCI: 12,0 ± 3,6 s
- GitHub Actions: 16,9 ± 7,4 s
- Buildkite: 19,4 ± 1,5 s
- Codemagic: 248,4 ± 174,0 s

## Elección

CircleCI pasa los tests en la imagen. Es el más rápido, y aunque empata con GitHub Actions, tiene menor desviación.

Buildkite los pasa con la versión de desarrollo. Entre los que quedan empata con GitHub Actions y tiene menor desviación.

GitHub Actions los pasa con la versión mínima, porque es el más rápido de los que quedan.

## Versiones de Python

Python no tiene versiones LTS: cada versión recibe correcciones de errores y, después, solo de seguridad ([estado de las versiones](https://devguide.python.org/versions/)). Los tests se pasan con tres, cada una en un solo sitio:

- La mínima, en GitHub Actions. Es la 3.11, la más antigua que todavía recibe parches de seguridad. El workflow la lee de `pyproject.toml` para no escribirla en dos sitios y la instala con [setup-python](https://github.com/actions/setup-python).
- La estable, en la imagen, que parte de `python:alpine` sin fijar la versión.
- La de desarrollo, en Buildkite, que la instala con [uv](https://docs.astral.sh/uv/concepts/python-versions/). Cuando pase a ser la estable, se cambia por la siguiente. Su *check run* se llama `version-desarrollo`, así que si falla solo ese, el fallo es de Python y no de la lógica.
