from types import MappingProxyType
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from .corte import CorteNumerico
from .posibilidad import Posibilidad
from .prioridad_carreras import PrioridadCarrera

CodigoMaster = str
Titulacion = str
PESO_MAXIMO_NOTA_MEDIA = 100
PESO_SIN_IDIOMAS = 0
PUNTUACION_MAXIMA = 10

class EstadoCorte(Enum):
    TODOS_ADMITIDOS = "TODOS_ADMITIDOS"
    SIN_ADJUDICACION = "SIN_ADJUDICACION"

POSIBILIDAD_POR_ESTADO = {
    EstadoCorte.TODOS_ADMITIDOS: Posibilidad.ENTRA_SEGURO,
    EstadoCorte.SIN_ADJUDICACION: Posibilidad.NO_SE_SABE,
}

@dataclass(frozen=True)
class Acceso:
    prioridad: PrioridadCarrera
    con_requisito_adicional: bool

@dataclass(frozen=True)
class Master:
    accesos: MappingProxyType[Titulacion, Acceso]
    ponderacion_nota_media: int
    ponderacion_idiomas: int
    corte: CorteNumerico | EstadoCorte

    def admite(self, titulacion: Titulacion) -> bool:
        return titulacion in self.accesos

    def pide_requisito_adicional(self, titulacion: Titulacion) -> bool:
        return self._acceso(titulacion).con_requisito_adicional

    def puntua_idiomas(self) -> bool:
        return self.ponderacion_idiomas > PESO_SIN_IDIOMAS

    def puntuacion_minima(self, nota_media: Decimal) -> Decimal:
        return self.ponderacion_nota_media * nota_media / PESO_MAXIMO_NOTA_MEDIA

    def puntuacion_maxima(self, nota_media: Decimal) -> Decimal:
        peso_resto = PESO_MAXIMO_NOTA_MEDIA - self.ponderacion_nota_media
        return self.puntuacion_minima(nota_media) + Decimal(peso_resto * PUNTUACION_MAXIMA) / PESO_MAXIMO_NOTA_MEDIA

    def posibilidad(self, titulacion: Titulacion, nota_media: Decimal) -> Posibilidad:
        acceso = self._acceso(titulacion)
        if isinstance(self.corte, EstadoCorte):
            return POSIBILIDAD_POR_ESTADO[self.corte]
        return self.corte.posibilidad(acceso.prioridad, self.puntuacion_minima(nota_media), self.puntuacion_maxima(nota_media))

    def _acceso(self, titulacion: Titulacion) -> Acceso:
        if not self.admite(titulacion):
            raise ValueError(f"El máster no admite la titulación {titulacion}.")
        return self.accesos[titulacion]
