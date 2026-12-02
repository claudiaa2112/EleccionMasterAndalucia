from types import MappingProxyType
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from .corte import CorteNumerico
from .prioridad_carreras import PrioridadCarrera

CodigoMaster = str
Titulacion = str
PESO_MAXIMO_NOTA_MEDIA = 100
PUNTUACION_MAXIMA = 10

class EstadoCorte(Enum):
    TODOS_ADMITIDOS = "TODOS_ADMITIDOS"
    SIN_ADJUDICACION = "SIN_ADJUDICACION"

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

    def puntuacion_minima(self, nota_media: Decimal) -> Decimal:
        return self.ponderacion_nota_media * nota_media / PESO_MAXIMO_NOTA_MEDIA

    def puntuacion_maxima(self, nota_media: Decimal) -> Decimal:
        peso_resto = PESO_MAXIMO_NOTA_MEDIA - self.ponderacion_nota_media
        return self.puntuacion_minima(nota_media) + Decimal(peso_resto * PUNTUACION_MAXIMA) / PESO_MAXIMO_NOTA_MEDIA
