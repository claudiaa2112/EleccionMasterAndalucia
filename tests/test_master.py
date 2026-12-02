import unittest
from decimal import Decimal
from types import MappingProxyType

from datos_del_dua import NOTA_MEDIA_CLAUDIA

from master.corte import CorteNumerico
from master.master import EstadoCorte, Master
from master.posibilidad import Posibilidad
from master.prioridad_carreras import PrioridadCarrera


class TestPuntuacionesDelMaster(unittest.TestCase):
    def test_la_minima_solo_cuenta_la_nota_media(self):
        for peso, minima in ((100, "7.061"), (60, "4.2366"), (0, "0")):
            with self.subTest(peso=peso):
                master = Master(accesos=MappingProxyType({}), ponderacion_nota_media=peso, ponderacion_idiomas=0,
                                corte=EstadoCorte.SIN_ADJUDICACION)
                self.assertEqual(master.puntuacion_minima(NOTA_MEDIA_CLAUDIA), Decimal(minima))

    def test_la_maxima_suma_un_10_en_el_resto_de_criterios(self):
        for peso, maxima in ((100, "7.061"), (60, "8.2366"), (0, "10")):
            with self.subTest(peso=peso):
                master = Master(accesos=MappingProxyType({}), ponderacion_nota_media=peso, ponderacion_idiomas=0,
                                corte=EstadoCorte.SIN_ADJUDICACION)
                self.assertEqual(master.puntuacion_maxima(NOTA_MEDIA_CLAUDIA), Decimal(maxima))


class TestPosibilidadEnElMaster(unittest.TestCase):
    def test_sin_puntuacion_de_corte_responde_lo_que_dice_su_estado(self):
        casos = ((EstadoCorte.TODOS_ADMITIDOS, Posibilidad.ENTRA_SEGURO), (EstadoCorte.SIN_ADJUDICACION, Posibilidad.NO_SE_SABE))
        for estado, esperada in casos:
            with self.subTest(estado=estado):
                master = Master(accesos=MappingProxyType({}), ponderacion_nota_media=60, ponderacion_idiomas=0, corte=estado)
                self.assertEqual(master.posibilidad(PrioridadCarrera.RESTO, NOTA_MEDIA_CLAUDIA), esperada)

    def test_con_puntuacion_de_corte_la_compara_con_sus_puntuaciones(self):
        master = Master(accesos=MappingProxyType({}), ponderacion_nota_media=60, ponderacion_idiomas=0,
                        corte=CorteNumerico(PrioridadCarrera.RESTO, Decimal("5.37")))
        self.assertEqual(master.posibilidad(PrioridadCarrera.RESTO, NOTA_MEDIA_CLAUDIA), Posibilidad.DEPENDE)
