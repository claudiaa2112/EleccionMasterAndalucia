from decimal import Decimal

from datos_del_dua import CATALOGO, CODIGOS_CATALOGO, FICHAS, NOTAS_CORTE, TITULACION, TestConConvocatoria

from master.convocatoria_master import ConvocatoriaMaster
from master.master import Acceso
from master.prioridad_carreras import PrioridadCarrera


class TestConvocatoriaDesdeLasPaginasDelDua(TestConConvocatoria):
    def test_un_master_de_dos_catalogos_junta_los_accesos_de_las_dos_titulaciones(self):
        convocatoria = ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO, "OTRA TITULACIÓN": CATALOGO}, NOTAS_CORTE)
        self.assertEqual(convocatoria.masters["492700"].accesos,
                         {TITULACION: Acceso(PrioridadCarrera.ALTA, False), "OTRA TITULACIÓN": Acceso(PrioridadCarrera.ALTA, False)})

    def test_no_se_pueden_cambiar_los_masteres_de_la_convocatoria(self):
        with self.assertRaises(TypeError):
            self.convocatoria.masters["999999"] = self.convocatoria.masters["492700"]

    def test_no_se_puede_sustituir_el_mapa_de_masters(self):
        with self.assertRaises(AttributeError):
            self.convocatoria.masters = {}

    def test_solo_entran_los_masteres_del_catalogo_de_claudia(self):
        self.assertEqual(sorted(self.convocatoria.posibilidades(TITULACION, Decimal("5"))), sorted(CODIGOS_CATALOGO))
