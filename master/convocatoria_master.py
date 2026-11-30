import re
from collections.abc import Mapping
from dataclasses import replace
from decimal import Decimal
from types import MappingProxyType

from .corte import CorteNumerico
from .master import Acceso, CodigoMaster, EstadoCorte, Master, Titulacion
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
PESO_SIN_IDIOMAS = 0
PESO_MAXIMO_NOTA_MEDIA = 100
PUNTUACION_MINIMA = 0
PUNTUACION_MAXIMA = 10
COLUMNA_CODIGO = 0
COLUMNA_BAREMO = 1
COLUMNA_PRIORIDAD = 3
POSIBILIDAD_POR_ESTADO = {
    EstadoCorte.TODOS_ADMITIDOS: Posibilidad.ENTRA_SEGURO,
    EstadoCorte.SIN_ADJUDICACION: Posibilidad.NO_SE_SABE,
}


class ConvocatoriaMaster:
    def __init__(self, fichas: Mapping[CodigoMaster, str], catalogos: Mapping[Titulacion, str], notas_corte: str):
        self._masters: dict[CodigoMaster, Master] = {}
        for titulacion, catalogo in catalogos.items():
            self._leer_catalogo(titulacion, catalogo, fichas)
        self._leer_notas_corte(notas_corte)
        self._rechazar_datos_imposibles()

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
            if titulacion in self._masters[codigo].accesos:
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
            if prioridad != SIN_ADJUDICAR:
                self._masters[codigo] = replace(self._masters[codigo], corte=(
                    EstadoCorte.TODOS_ADMITIDOS if puntuacion.startswith(MARCA_TODOS_ADMITIDOS)
                    else CorteNumerico(PrioridadCarrera[prioridad], Decimal(puntuacion.replace(",", ".")))))

    def _rechazar_datos_imposibles(self) -> None:
        if not all(PESO_SIN_NOTA_MEDIA <= master.ponderacion_nota_media <= PESO_MAXIMO_NOTA_MEDIA for master in self._masters.values()):
            raise ValueError(f"El peso de la nota media debe estar entre {PESO_SIN_NOTA_MEDIA} y {PESO_MAXIMO_NOTA_MEDIA}.")
        if not all(PUNTUACION_MINIMA <= master.corte.puntuacion <= PUNTUACION_MAXIMA
                   for master in self._masters.values() if isinstance(master.corte, CorteNumerico)):
            raise ValueError(f"La puntuación del último admitido debe estar entre {PUNTUACION_MINIMA} y {PUNTUACION_MAXIMA}.")

    def posibilidades(self, titulacion: Titulacion, nota_media: Decimal) -> dict[CodigoMaster, Posibilidad]:
        return {codigo: self._posibilidad(codigo, master.accesos[titulacion], nota_media)
                for codigo, master in self.masters_que_admiten(titulacion).items()}

    def masters_que_admiten(self, titulacion: Titulacion) -> dict[CodigoMaster, Master]:
        masters = {codigo: master for codigo, master in self._masters.items() if titulacion in master.accesos}
        if not masters:
            raise ValueError(f"No hay catálogo de la titulación {titulacion}.")
        return masters

    def _posibilidad(self, codigo: CodigoMaster, acceso: Acceso, nota_media: Decimal) -> Posibilidad:
        if nota_media < NOTA_MEDIA_MINIMA or nota_media > PUNTUACION_MAXIMA:
            raise ValueError(f"La nota media debe estar entre {NOTA_MEDIA_MINIMA} y {PUNTUACION_MAXIMA}.")
        master = self._masters[codigo]
        if isinstance(master.corte, EstadoCorte):
            return POSIBILIDAD_POR_ESTADO[master.corte]
        prioridad = acceso.prioridad.value
        if prioridad > master.corte.prioridad.value:
            return Posibilidad.ENTRA_SEGURO
        if prioridad < master.corte.prioridad.value:
            return Posibilidad.NO_ENTRA
        if self._puntuacion_minima(codigo, nota_media) >= master.corte.puntuacion:
            return Posibilidad.ENTRA_SEGURO
        if self._puntuacion_maxima(codigo, nota_media) >= master.corte.puntuacion:
            return Posibilidad.DEPENDE
        return Posibilidad.NO_ENTRA

    def _puntuacion_minima(self, codigo: CodigoMaster, nota_media: Decimal) -> Decimal:
        return self._masters[codigo].ponderacion_nota_media * nota_media / PESO_MAXIMO_NOTA_MEDIA

    def _puntuacion_maxima(self, codigo: CodigoMaster, nota_media: Decimal) -> Decimal:
        peso_resto = PESO_MAXIMO_NOTA_MEDIA - self._masters[codigo].ponderacion_nota_media
        return self._puntuacion_minima(codigo, nota_media) + Decimal(peso_resto * PUNTUACION_MAXIMA) / PESO_MAXIMO_NOTA_MEDIA

    def con_requisito_adicional(self, titulacion: Titulacion) -> list[CodigoMaster]:
        return [codigo for codigo, master in self.masters_que_admiten(titulacion).items()
                if master.accesos[titulacion].con_requisito_adicional]

    def puntuan_idiomas(self, titulacion: Titulacion) -> list[CodigoMaster]:
        return [codigo for codigo, master in self.masters_que_admiten(titulacion).items() if master.ponderacion_idiomas > PESO_SIN_IDIOMAS]
