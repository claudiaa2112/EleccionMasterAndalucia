from datos_del_dua import TestConConvocatoria


class TestPesoDeLaNotaMediaEnLaFicha(TestConConvocatoria):
    def test_el_peso_de_la_nota_media_sale_de_la_ficha_o_es_cero(self):
        casos = (("492700", 100), ("A06400", 80), ("807203", 0))
        for codigo, peso in casos:
            with self.subTest(codigo=codigo):
                self.assertEqual(self.convocatoria.masters[codigo].ponderacion_nota_media, peso)


class TestIdiomasEnLaFicha(TestConConvocatoria):
    def test_el_peso_de_los_idiomas_sale_de_la_ficha_o_es_cero(self):
        casos = (("518302", 10), ("493003", 20), ("492700", 0))
        for codigo, peso in casos:
            with self.subTest(codigo=codigo):
                self.assertEqual(self.convocatoria.masters[codigo].ponderacion_idiomas, peso)
