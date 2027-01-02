# EleccionMasterAndalucia
## Descripción

Soy estudiante de último curso de Ingeniería Informática y el año que viene me gustaría seguir formándome cursando un máster. 
Lo único que tengo decidido es que quiero hacerlo en alguna universidad de Andalucía, pero tengo que averiguar qué másteres son afines al grado que he estudiado y en cuáles de ellos tengo opciones reales de entrar. 
Me recomendaron ver las opciones en la web del Distrito Único Andaluz (DUA), pero me salen cientos de resultados y tardo mucho en ir viendo la ficha de cada máster y en calcular si es, o no, una opción viable para mí, ya que tengo que tener en cuenta la prioridad que tiene mi carrera con respecto a cada máster, la nota de corte de la última adjudicación y, además, al abrir varias fichas de algunos másteres que me han llamado la atención, me he dado cuenta de que la nota de corte no siempre es comparable a la que tengo en mi expediente, porque algunos másteres tienen en cuenta otros criterios, como, por ejemplo, si tengo algún certificado de idiomas o formación complementaria (como cursos u otras titulaciones).

Para saber si tengo opciones en un máster, los únicos datos que tengo que aportar yo son mi
titulación, mi nota media y mis certificados de idiomas u otros méritos, si los tengo. Todo lo
demás está publicado en la web del DUA.

## Fuentes de datos

Todos los datos los saco del portal del Distrito Único Andaluz (DUA), la web oficial de la
Junta de Andalucía para acceder a los másteres de las universidades públicas andaluzas. La
información aparece escrita directamente en cada página, ordenada en tablas, así que se
puede leer y procesar sin herramientas especiales. Además, en todas las páginas cada máster
aparece con el mismo código, de seis cifras o, en los másteres de la Universidad
Internacional de Andalucía, una A seguida de cinco cifras, y eso me permite juntar lo que
dice cada una sobre un mismo máster.

- Catálogo de másteres para mi grado: en el [buscador de másteres](https://www.juntadeandalucia.es/economiaconocimientoempresasyuniversidad/sguit/mo_catalogo_top.php),
  eligiendo mi titulación, Grado en Ingeniería Informática, sale la lista de másteres que la
  admiten y con qué prioridad (alta, media o baja). Si la prioridad aparece en rojo, hay que
  cumplir un requisito adicional que se explica en la ficha del máster. Por ejemplo, el
  máster en Ingeniería Informática de Granada, con código 492700, tiene prioridad alta para
  mi grado.
- Notas de corte: en [esta página](https://www.juntadeandalucia.es/economiaconocimientoempresasyuniversidad/sguit/convocatorias/master_consulta_adj/notas_corte_adj.php)
  están las notas de corte de la última adjudicación, la de la admisión al curso 2026/2027.
  Para cada máster aparece la prioridad y la puntuación del último estudiante que entró.
  Cuando pone 0,01 con dos asteriscos, quiere decir que entraron todos los que lo pidieron
  con esa prioridad o una mayor. En el máster 492700, el último que entró tenía prioridad
  "resto" y 5 puntos.
- Ficha de cada máster: cada máster tiene su ficha, por ejemplo
  [la del máster 492700](https://www.juntadeandalucia.es/economiaconocimientoempresasyuniversidad/sguit/mo_catalogo_ficha.php?c_peticion=492700).
  En ella se explica qué se tiene en cuenta para puntuar a cada estudiante y cuánto pesa
  cada cosa, además de los requisitos adicionales. En el 492700 solo cuenta la nota media
  del expediente.

Según su [aviso legal](https://www.juntadeandalucia.es/informacion/legal.html), los
contenidos del portal de la Junta de Andalucía, del que forma parte el DUA, se pueden
reutilizar con licencia Creative Commons Reconocimiento 3.0, indicando que la información se
ha obtenido del Portal de la Junta de Andalucía.

## Qué responde

La clase ConvocatoriaMaster, en [master/convocatoria_master.py](master/convocatoria_master.py),
es la única fuente de verdad de los másteres: se crea con las fichas, los catálogos de las
titulaciones y las notas de corte del DUA, y guarda cada máster una sola vez, por su código.
Su lógica de negocio es sacar de cada página lo que dice de cada máster, juntarlo por el
código rechazando los datos imposibles y responder a partir de cada máster, que calcula la
puntuación mínima y máxima de quien pregunta y la compara con la del último admitido. Su método
posibilidades recibe una titulación y una nota media y dice, para cada máster que admite esa
titulación, si se entraría seguro, si depende de cómo valore la comisión el resto de
méritos, si no se entraría ni con la máxima valoración o si no se puede saber porque el
máster no se adjudicó. Su método con_requisito_adicional dice en cuáles esa prioridad solo
vale si se cumple un requisito adicional, que hay que mirar en la ficha. Su método
puntuan_idiomas dice en cuáles puntúa el conocimiento de idiomas, es decir, en cuáles un
certificado como el B2 puede sumar; cuánto suma no se puede calcular, porque las fichas no
lo dicen. Leer el HTML de las
páginas no es lógica de negocio y está aparte, en [master/tablas_html.py](master/tablas_html.py).
En el servicio web que se desplegará más adelante, será lo que responda cuando alguien
indique su titulación y su nota media.

Los tests usan recortes reales de las tres páginas, guardados en
[tests/paginas_dua](tests/paginas_dua), con la indicación de que la información se ha
obtenido del Portal de la Junta de Andalucía.

## Cómo preparar el proyecto, comprobar el código y ejecutar los tests

Hace falta tener [uv](https://docs.astral.sh/uv/getting-started/installation/), que
instala la última versión de Python si no está y las dependencias del proyecto, y
poethepoet, que se instala con `uv tool install poethepoet`. Desde la carpeta del proyecto:

```bash
poe install   # instala la última versión de Python si hace falta y las dependencias del proyecto
poe check     # comprueba que la sintaxis del código es correcta
poe test      # ejecuta los tests
```

poe check lee todos los ficheros de la carpeta master y avisa si alguno tiene un error de
sintaxis, indicando el fichero y la línea, sin escribir nada en disco. No revisa el estilo
ni los tipos.

Los tests también se pueden ejecutar sin instalar nada más que Docker, con la
[imagen del proyecto](https://hub.docker.com/r/claudiaa2112/eleccionmasterandalucia), que
trae la última versión de Python, uv y poethepoet. Desde la carpeta del proyecto:

```bash
docker run -t -v `pwd`:/app/test claudiaa2112/eleccionmasterandalucia
```

El contenedor ejecuta poe test sobre la carpeta del proyecto, montada en /app/test, sin
escribir nada en ella ([tests en el contenedor](docs/objetivos/objetivo-5/capturas/tests-contenedor.png),
[ficheros del contenedor](docs/objetivos/objetivo-5/capturas/ficheros-contenedor.png)).

## Documentación de los objetivos
- [Objetivo 0: tarjeta del juego de rol y configuración del repositorio](docs/objetivos/objetivo-0/objetivo-0.md)
- Objetivo 1: [personas](docs/objetivos/objetivo-1/personas.md), [user journeys](docs/objetivos/objetivo-1/user-journeys.md), [historias de usuario](docs/objetivos/objetivo-1/historias-usuario.md) y [milestones](docs/objetivos/objetivo-1/milestones.md)
- [Objetivo 3: elección de las herramientas para automatizar tareas](docs/objetivos/objetivo-3/automatizacion.md)
- [Objetivo 4: elección de las herramientas para los tests](docs/objetivos/objetivo-4/tests.md)
- [Objetivo 5: elección de la imagen base del contenedor](docs/objetivos/objetivo-5/contenedor.md)
- [Objetivo 6: elección de los sistemas de integración continua](docs/objetivos/objetivo-6/integracion-continua.md)
