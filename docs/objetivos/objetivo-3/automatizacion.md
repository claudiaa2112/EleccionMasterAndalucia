# Herramientas para automatizar tareas

Hacía falta una forma común de instalar las dependencias y ejecutar las tareas
([issue #23](https://github.com/claudiaa2112/EleccionMasterAndalucia/issues/23)).

## Gestor de dependencias

### Criterios

- Que siga el estándar pyproject.toml.
- Lo que tarda en instalarse.

### Opciones

- uv: sigue el estándar pyproject.toml. Se instala en 3,35 s ([captura](capturas/uv.png)).
- Poetry: sigue el estándar pyproject.toml. Se instala en 34,40 s
  ([captura](capturas/poetry.png)).
- PDM: sigue el estándar pyproject.toml. Se instala en 22,60 s ([captura](capturas/pdm.png)).
- Hatch: sigue el estándar pyproject.toml. Se instala en 4,51 s
  ([captura](capturas/hatch.png)).

### Elección

Las cuatro siguen el estándar pyproject.toml, así que decide lo que tardan en instalarse.
uv es la más rápida, con 3,35 s, frente a los 4,51 s de Hatch, los 22,60 s de PDM y los
34,40 s de Poetry. Por eso elijo uv.

## Gestor de tareas

### Criterios

- Lo que tarda en instalarse.
- Lo que tarda en ejecutar la tarea check.

### Opciones

- Make: las tareas se definen en un Makefile. Ya estaba instalado en el sistema
  ([captura](capturas/make-instalado.png)), así que no hay tiempo de instalación, y ejecuta
  la tarea check en 0,09 s ([captura](capturas/make.png)).
- just: las tareas se definen en un justfile. Se instala en 1,96 s
  ([captura](capturas/just.png)) y ejecuta la tarea check en 0,12 s
  ([captura](capturas/just1.png)).
- poethepoet: las tareas se definen dentro de pyproject.toml, y funciona con cualquier
  gestor de dependencias, no solo con Poetry. Se instala en 2,88 s y ejecuta la tarea check
  en 0,31 s ([captura](capturas/poethepoet.png)).
- PDM: las tareas se definen dentro de pyproject.toml. Se instala en 22,60 s
  ([captura](capturas/pdm.png)) y ejecuta la tarea check en 1,28 s
  ([captura](capturas/pdm1.png)).
- Hatch: las tareas se definen dentro de pyproject.toml. Se instala en 4,51 s
  ([captura](capturas/hatch.png)) y ejecuta la tarea check en 0,48 s
  ([captura](capturas/hatch1.png)).

### Elección

Make es el que menos tarda en los dos criterios: ya estaba instalado, así que no añade
tiempo de instalación, y ejecuta la tarea check en 0,09 s, frente a los 0,12 s de just,
los 0,31 s de poethepoet, los 0,48 s de Hatch y los 1,28 s de PDM. Por eso elijo Make.

Al pasar los tests a un contenedor, Make deja de estar instalado y hay que añadirlo a la
imagen, igual que cualquier otro gestor. Por eso paso a poethepoet, el más rápido de los que
definen las tareas en pyproject.toml, así que no hace falta arrastrar un fichero aparte.
