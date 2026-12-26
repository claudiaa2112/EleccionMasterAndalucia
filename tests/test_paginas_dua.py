import unittest

from datos_del_dua import CATALOGO, FICHAS, NOTAS_CORTE, TITULACION

from master.configuracion import registro
from master.convocatoria_master import ConvocatoriaMaster
from master.master import Acceso
from master.prioridad_carreras import PrioridadCarrera


class TestConvocatoriaDesdeLasPaginasDelDua(unittest.TestCase):
    def test_un_master_de_dos_catalogos_junta_los_accesos_de_las_dos_titulaciones(self):
        convocatoria = ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO, "OTRA TITULACIÓN": CATALOGO}, NOTAS_CORTE, registro())
        self.assertEqual(convocatoria.masters["492700"].accesos,
                         {TITULACION: Acceso(PrioridadCarrera.ALTA, False), "OTRA TITULACIÓN": Acceso(PrioridadCarrera.ALTA, False)})
