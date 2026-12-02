import unittest
from decimal import Decimal
from types import MappingProxyType

from datos_del_dua import NOTA_MEDIA_CLAUDIA

from master.master import EstadoCorte, Master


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
