import unittest
from decimal import Decimal

from master.corte import CorteNumerico
from master.posibilidad import Posibilidad
from master.prioridad_carreras import PrioridadCarrera

CORTE = CorteNumerico(PrioridadCarrera.MEDIA, Decimal("6.00"))


class TestPosibilidadFrenteAlCorte(unittest.TestCase):
    def test_la_prioridad_decide_antes_que_la_puntuacion(self):
        casos = ((PrioridadCarrera.ALTA, Decimal("0"), Posibilidad.ENTRA_SEGURO),
                 (PrioridadCarrera.BAJA, Decimal("10"), Posibilidad.NO_ENTRA))
        for prioridad, puntuacion, esperada in casos:
            with self.subTest(prioridad=prioridad):
                self.assertEqual(CORTE.posibilidad(prioridad, puntuacion, puntuacion), esperada)

    def test_con_la_misma_prioridad_decide_la_puntuacion(self):
        casos = ((Decimal("6.00"), Decimal("6.00"), Posibilidad.ENTRA_SEGURO),
                 (Decimal("5.99"), Decimal("6.00"), Posibilidad.DEPENDE),
                 (Decimal("5.99"), Decimal("5.99"), Posibilidad.NO_ENTRA))
        for minima, maxima, esperada in casos:
            with self.subTest(minima=minima, maxima=maxima):
                self.assertEqual(CORTE.posibilidad(PrioridadCarrera.MEDIA, minima, maxima), esperada)
