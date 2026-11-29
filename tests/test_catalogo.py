
from datos_del_dua import CATALOGO, CODIGOS_CATALOGO, FICHAS, NOTAS_CORTE, TITULACION, TestConConvocatoria

from master.convocatoria_master import ConvocatoriaMaster
from master.master import Acceso
from master.prioridad_carreras import PrioridadCarrera


class TestPrioridadDeClaudiaEnElCatalogo(TestConConvocatoria):
    def test_la_prioridad_de_claudia_en_cada_master_sale_del_catalogo(self):
        casos = (("492700", Acceso(PrioridadCarrera.ALTA, False)),
                 ("407908", Acceso(PrioridadCarrera.MEDIA, True)),
                 ("A06400", Acceso(PrioridadCarrera.ALTA, False)))
        for codigo, acceso in casos:
            with self.subTest(codigo=codigo):
                self.assertEqual(self.convocatoria.masters[codigo].accesos[TITULACION], acceso)

    def test_cada_master_del_catalogo_aparece_una_sola_vez(self):
        admiten = self.convocatoria.masters_que_admiten(TITULACION)
        self.assertEqual(sorted(admiten), sorted(CODIGOS_CATALOGO))

    def test_no_se_puede_cambiar_la_prioridad_de_un_master(self):
        with self.assertRaises(TypeError):
            self.convocatoria.masters["492700"].accesos[TITULACION] = Acceso(PrioridadCarrera.RESTO, False)

    def test_rechaza_un_catalogo_con_un_master_repetido(self):
        with self.assertRaisesRegex(ValueError, "repetido en el catálogo"):
            ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO + CATALOGO}, NOTAS_CORTE)
