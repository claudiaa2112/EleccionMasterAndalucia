import unittest
from decimal import Decimal

from datos_del_dua import CATALOGO, CODIGOS_CATALOGO, FICHAS, NOTA_MEDIA_CLAUDIA, NOTAS_CORTE, TITULACION, TestConConvocatoria

from master.configuracion import registro
from master.convocatoria_master import ConvocatoriaMaster
from master.corte import CorteNumerico
from master.posibilidad import Posibilidad
from master.prioridad_carreras import PrioridadCarrera

FICHA_492700 = FICHAS["492700"]
PESO_492700 = '<td class="text-right">100</td>'
CORTE_492700 = "<b>RESTO</b>-5,00"


class TestCodigoMaster(unittest.TestCase):
    def test_rechaza_un_codigo_que_no_usa_el_dua(self):
        for codigo in ("49270", "4927000", "49270A", "A0640", "B06400", ""):
            with self.subTest(codigo=codigo), self.assertRaisesRegex(ValueError, "6 cifras, o una A y 5 cifras"):
                ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO.replace("<td>492700</td>", f"<td>{codigo}</td>")}, NOTAS_CORTE, registro())


class TestFichaDelMaster(unittest.TestCase):
    def test_rechaza_un_master_del_catalogo_sin_ficha(self):
        fichas = {codigo: ficha for codigo, ficha in FICHAS.items() if codigo != "492700"}
        with self.assertRaisesRegex(ValueError, "Falta la ficha del máster 492700"):
            ConvocatoriaMaster(fichas, {TITULACION: CATALOGO}, NOTAS_CORTE, registro())


class TestPesoNotaMedia(unittest.TestCase):
    def test_rechaza_un_peso_fuera_de_0_a_100(self):
        for peso in ("-1", "101"):
            with self.subTest(peso=peso), self.assertRaisesRegex(ValueError, "entre 0 y 100"):
                ficha = FICHA_492700.replace(PESO_492700, f'<td class="text-right">{peso}</td>')
                ConvocatoriaMaster(FICHAS | {"492700": ficha}, {TITULACION: CATALOGO}, NOTAS_CORTE, registro())


class TestPuntuacionCorte(unittest.TestCase):
    def test_acepta_una_puntuacion_en_los_limites(self):
        for texto, puntuacion in (("0,00", Decimal("0")), ("10,00", Decimal("10"))):
            with self.subTest(puntuacion=texto):
                notas_corte = NOTAS_CORTE.replace(CORTE_492700, f"<b>RESTO</b>-{texto}")
                convocatoria = ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO}, notas_corte, registro())
                self.assertEqual(convocatoria.masters["492700"].corte, CorteNumerico(PrioridadCarrera.RESTO, puntuacion))

    def test_rechaza_una_puntuacion_por_encima_de_10(self):
        with self.assertRaisesRegex(ValueError, "entre 0 y 10"):
            ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO}, NOTAS_CORTE.replace(CORTE_492700, "<b>RESTO</b>-10,01"), registro())


class TestPosibilidades(TestConConvocatoria):
    def test_claudia_sabe_su_posibilidad_en_cada_master_de_su_catalogo(self):
        esperadas = {"102902": Posibilidad.DEPENDE, "324208": Posibilidad.NO_SE_SABE,
                     "407908": Posibilidad.NO_ENTRA, "492700": Posibilidad.ENTRA_SEGURO,
                     "493003": Posibilidad.ENTRA_SEGURO, "518302": Posibilidad.NO_ENTRA,
                     "803141": Posibilidad.NO_SE_SABE, "807203": Posibilidad.NO_ENTRA,
                     "A06400": Posibilidad.ENTRA_SEGURO}
        self.assertEqual(self.convocatoria.posibilidades(TITULACION, NOTA_MEDIA_CLAUDIA), esperadas)

    def test_claudia_sabe_en_que_masteres_su_prioridad_pide_un_requisito_adicional(self):
        self.assertEqual(self.convocatoria.con_requisito_adicional(TITULACION), ["407908"])

    def test_claudia_sabe_en_que_masteres_puede_sumar_su_b2(self):
        self.assertEqual(self.convocatoria.puntuan_idiomas(TITULACION), ["407908", "493003", "518302"])

    def test_acepta_una_nota_media_en_los_limites(self):
        for nota_media in (Decimal("5"), Decimal("10")):
            with self.subTest(nota_media=nota_media):
                self.assertEqual(len(self.convocatoria.posibilidades(TITULACION, nota_media)), len(CODIGOS_CATALOGO))

    def test_rechaza_una_titulacion_sin_catalogo(self):
        with self.assertRaisesRegex(ValueError, "No hay catálogo de la titulación GRADO EN INFORMÁTICA"):
            self.convocatoria.posibilidades("GRADO EN INFORMÁTICA", NOTA_MEDIA_CLAUDIA)

    def test_rechaza_una_nota_media_fuera_de_5_a_10(self):
        for nota_media in (Decimal("4.99"), Decimal("10.01")):
            with self.subTest(nota_media=nota_media), self.assertRaisesRegex(ValueError, "entre 5 y 10"):
                self.convocatoria.posibilidades(TITULACION, nota_media)


class TestRegistroDeActividad(TestConConvocatoria):
    def test_deja_constancia_de_cuantos_masteres_ha_leido(self):
        registro_convocatoria = registro()
        with self.assertLogs(registro_convocatoria, "INFO") as registrado:
            ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO}, NOTAS_CORTE, registro_convocatoria)
        self.assertEqual(registrado.output, [f"INFO:convocatoria:convocatoria leída con {len(CODIGOS_CATALOGO)} másteres"])

    def test_deja_constancia_de_por_que_no_puede_leer_las_paginas(self):
        registro_convocatoria = registro()
        with self.assertLogs(registro_convocatoria, "ERROR") as registrado, self.assertRaises(ValueError):
            ConvocatoriaMaster(FICHAS, {TITULACION: CATALOGO + CATALOGO}, NOTAS_CORTE, registro_convocatoria)
        self.assertEqual(registrado.output,
                         [f"ERROR:convocatoria:no se pueden leer las páginas del DUA: Hay un máster repetido en el catálogo de {TITULACION}."])

    def test_deja_constancia_de_lo_que_contesta_a_claudia(self):
        with self.assertLogs(self.registro, "INFO") as registrado:
            posibilidades = self.convocatoria.posibilidades(TITULACION, NOTA_MEDIA_CLAUDIA)
            requisito = self.convocatoria.con_requisito_adicional(TITULACION)
            idiomas = self.convocatoria.puntuan_idiomas(TITULACION)
        self.assertEqual(registrado.output,
                         [f"INFO:convocatoria:posibilidades de {TITULACION} con nota {NOTA_MEDIA_CLAUDIA}: {posibilidades}",
                          f"INFO:convocatoria:másteres de {TITULACION} con requisito adicional: {requisito}",
                          f"INFO:convocatoria:másteres de {TITULACION} que puntúan idiomas: {idiomas}"])

    def test_deja_constancia_de_por_que_no_puede_contestar(self):
        with self.assertLogs(self.registro, "ERROR") as registrado:
            for titulacion, nota_media in (("GRADO EN INFORMÁTICA", NOTA_MEDIA_CLAUDIA), (TITULACION, Decimal("4.99"))):
                with self.assertRaises(ValueError):
                    self.convocatoria.posibilidades(titulacion, nota_media)
        self.assertEqual(registrado.output, ["ERROR:convocatoria:No hay catálogo de la titulación GRADO EN INFORMÁTICA.",
                                             "ERROR:convocatoria:La nota media debe estar entre 5 y 10."])
