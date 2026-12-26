import logging
import re
from collections.abc import Mapping
from dataclasses import replace
from decimal import Decimal
from types import MappingProxyType

from .corte import CorteNumerico
from .master import PESO_MAXIMO_NOTA_MEDIA, PESO_SIN_IDIOMAS, PUNTUACION_MAXIMA, Acceso, CodigoMaster, EstadoCorte, Master, Titulacion
from .posibilidad import Posibilidad
from .prioridad_carreras import PrioridadCarrera
from .tablas_html import celdas_de_la_fila, esta_en_rojo, filas_de_la_pagina, texto_de_la_celda

FORMA_CODIGO_MASTER = re.compile(r"\d{6}|A\d{5}")
NOTA_MEDIA_MINIMA = 5
SIN_ADJUDICAR = "AÚN SIN ADJ."
MARCA_TODOS_ADMITIDOS = "**"
CRITERIO_NOTA_MEDIA = "NOTA MEDIA DEL EXPEDIENTE ACADEMICO"
CRITERIO_IDIOMAS = "CONOCIMIENTO DE IDIOMAS"
PESO_SIN_NOTA_MEDIA = 0
PUNTUACION_MINIMA = 0
COLUMNA_CODIGO = 0
COLUMNA_BAREMO = 1
COLUMNA_PRIORIDAD = 3


class ConvocatoriaMaster:
    def __init__(self, fichas: Mapping[CodigoMaster, str], catalogos: Mapping[Titulacion, str], notas_corte: str,
                 registro: logging.Logger):
        self._registro = registro
        self._masters: dict[CodigoMaster, Master] = {}
        try:
            for titulacion, catalogo in catalogos.items():
                self._leer_catalogo(titulacion, catalogo, fichas)
            self._leer_notas_corte(notas_corte)
        except ValueError as error:
            self._registro.error("no se pueden leer las páginas del DUA: %s", error)
            raise
        self._registro.info("convocatoria leída con %d másteres", len(self._masters))

    @property
    def masters(self) -> Mapping[CodigoMaster, Master]:
        return MappingProxyType(self._masters)

    def _leer_ficha(self, codigo: CodigoMaster, fichas: Mapping[CodigoMaster, str], accesos: Mapping[Titulacion, Acceso]) -> None:
        if codigo not in fichas:
            raise ValueError(f"Falta la ficha del máster {codigo}.")
        peso = PESO_SIN_NOTA_MEDIA
        peso_idiomas = PESO_SIN_IDIOMAS
        for fila in filas_de_la_pagina(fichas[codigo]):
            if CRITERIO_NOTA_MEDIA in fila:
                peso = int(texto_de_la_celda(celdas_de_la_fila(fila)[COLUMNA_BAREMO]))
            if CRITERIO_IDIOMAS in fila:
                peso_idiomas = int(texto_de_la_celda(celdas_de_la_fila(fila)[COLUMNA_BAREMO]))
        if not PESO_SIN_NOTA_MEDIA <= peso <= PESO_MAXIMO_NOTA_MEDIA:
            raise ValueError(f"El peso de la nota media del máster {codigo} debe estar entre {PESO_SIN_NOTA_MEDIA} y {PESO_MAXIMO_NOTA_MEDIA}.")
        self._masters[codigo] = Master(accesos=MappingProxyType(accesos),
                                       ponderacion_nota_media=peso,
                                       ponderacion_idiomas=peso_idiomas,
                                       corte=EstadoCorte.SIN_ADJUDICACION)

    def _leer_catalogo(self, titulacion: Titulacion, catalogo: str, fichas: Mapping[CodigoMaster, str]) -> None:
        for fila in filas_de_la_pagina(catalogo):
            celdas = celdas_de_la_fila(fila)
            if len(celdas) <= COLUMNA_PRIORIDAD:
                continue
            codigo = texto_de_la_celda(celdas[COLUMNA_CODIGO])
            if not FORMA_CODIGO_MASTER.fullmatch(codigo):
                raise ValueError("El código del máster debe tener 6 cifras, o una A y 5 cifras.")
            acceso = Acceso(PrioridadCarrera[texto_de_la_celda(celdas[COLUMNA_PRIORIDAD])], esta_en_rojo(celdas[COLUMNA_PRIORIDAD]))
            if codigo not in self._masters:
                self._leer_ficha(codigo, fichas, {titulacion: acceso})
                continue
            if self._masters[codigo].admite(titulacion):
                raise ValueError(f"Hay un máster repetido en el catálogo de {titulacion}.")
            accesos = {**self._masters[codigo].accesos, titulacion: acceso}
            self._masters[codigo] = replace(self._masters[codigo], accesos=MappingProxyType(accesos))

    def _leer_notas_corte(self, notas_corte: str) -> None:
        leidos = set()
        for fila in filas_de_la_pagina(notas_corte):
            celdas = celdas_de_la_fila(fila)
            if len(celdas) <= COLUMNA_PRIORIDAD:
                continue
            codigo = texto_de_la_celda(celdas[COLUMNA_CODIGO])
            if codigo not in self._masters:
                continue
            if codigo in leidos:
                raise ValueError("Hay un máster repetido en las notas de corte.")
            leidos.add(codigo)
            prioridad, puntuacion = texto_de_la_celda(celdas[COLUMNA_PRIORIDAD]).split("-")
            if prioridad == SIN_ADJUDICAR:
                continue
            if puntuacion.startswith(MARCA_TODOS_ADMITIDOS):
                corte = EstadoCorte.TODOS_ADMITIDOS
            else:
                corte = CorteNumerico(PrioridadCarrera[prioridad], Decimal(puntuacion.replace(",", ".")))
                if not PUNTUACION_MINIMA <= corte.puntuacion <= PUNTUACION_MAXIMA:
                    raise ValueError(f"La puntuación del último admitido del máster {codigo} debe estar entre {PUNTUACION_MINIMA} y {PUNTUACION_MAXIMA}.")
            self._masters[codigo] = replace(self._masters[codigo], corte=corte)

    def posibilidades(self, titulacion: Titulacion, nota_media: Decimal) -> dict[CodigoMaster, Posibilidad]:
        masters = self.masters_que_admiten(titulacion)
        if nota_media < NOTA_MEDIA_MINIMA or nota_media > PUNTUACION_MAXIMA:
            mensaje = f"La nota media debe estar entre {NOTA_MEDIA_MINIMA} y {PUNTUACION_MAXIMA}."
            self._registro.error(mensaje)
            raise ValueError(mensaje)
        posibilidades = {codigo: master.posibilidad(titulacion, nota_media) for codigo, master in masters.items()}
        self._registro.info("posibilidades de %s con nota %s: %s", titulacion, nota_media, posibilidades)
        return posibilidades

    def masters_que_admiten(self, titulacion: Titulacion) -> dict[CodigoMaster, Master]:
        masters = {codigo: master for codigo, master in self._masters.items() if master.admite(titulacion)}
        if not masters:
            mensaje = f"No hay catálogo de la titulación {titulacion}."
            self._registro.error(mensaje)
            raise ValueError(mensaje)
        return masters

    def con_requisito_adicional(self, titulacion: Titulacion) -> list[CodigoMaster]:
        codigos = [codigo for codigo, master in self.masters_que_admiten(titulacion).items()
                   if master.pide_requisito_adicional(titulacion)]
        self._registro.info("másteres de %s con requisito adicional: %s", titulacion, codigos)
        return codigos

    def puntuan_idiomas(self, titulacion: Titulacion) -> list[CodigoMaster]:
        codigos = [codigo for codigo, master in self.masters_que_admiten(titulacion).items() if master.puntua_idiomas()]
        self._registro.info("másteres de %s que puntúan idiomas: %s", titulacion, codigos)
        return codigos
