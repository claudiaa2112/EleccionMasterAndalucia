from decimal import Decimal

from datos_del_dua import CODIGOS_CATALOGO, TITULACION, TestConConvocatoria

from master.corte import CorteNumerico
from master.master import Acceso
from master.prioridad_carreras import PrioridadCarrera


class TestConvocatoriaDesdeLasPaginasDelDua(TestConConvocatoria):
    def test_cada_master_del_catalogo_junta_lo_que_dicen_de_el_las_tres_paginas(self):
        casos = (("492700", Acceso(PrioridadCarrera.ALTA, False), 100, CorteNumerico(PrioridadCarrera.RESTO, Decimal("5.00"))),
                 ("A06400", Acceso(PrioridadCarrera.ALTA, False), 80, CorteNumerico(PrioridadCarrera.MEDIA, Decimal("6.01"))))
        for codigo, acceso, peso, corte in casos:
            with self.subTest(codigo=codigo):
                master = self.convocatoria.masters[codigo]
                self.assertEqual((master.accesos, master.ponderacion_nota_media, master.corte),
                                 ({TITULACION: acceso}, peso, corte))

    def test_no_se_pueden_cambiar_los_masteres_de_la_convocatoria(self):
        with self.assertRaises(TypeError):
            self.convocatoria.masters["999999"] = self.convocatoria.masters["492700"]

    def test_no_se_puede_sustituir_el_mapa_de_masters(self):
        with self.assertRaises(AttributeError):
            self.convocatoria.masters = {}

    def test_solo_entran_los_masteres_del_catalogo_de_claudia(self):
        self.assertEqual(sorted(self.convocatoria.posibilidades(TITULACION, Decimal("5"))), sorted(CODIGOS_CATALOGO))
