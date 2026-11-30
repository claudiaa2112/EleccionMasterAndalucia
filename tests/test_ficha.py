from datos_del_dua import TestConConvocatoria


class TestPesoDeLaNotaMediaEnLaFicha(TestConConvocatoria):
    def test_el_peso_de_la_nota_media_sale_de_la_ficha_del_master(self):
        casos = (("492700", 100), ("A06400", 80))
        for codigo, peso in casos:
            with self.subTest(codigo=codigo):
                self.assertEqual(self.convocatoria.masters[codigo].ponderacion_nota_media, peso)

    def test_si_la_ficha_no_puntua_la_nota_media_su_peso_es_cero(self):
        self.assertEqual(self.convocatoria.masters["807203"].ponderacion_nota_media, 0)


class TestIdiomasEnLaFicha(TestConConvocatoria):
    def test_si_puntua_los_idiomas_sale_de_la_ficha_del_master(self):
        casos = (("518302", True), ("493003", True), ("492700", False))
        for codigo, puntua_idiomas in casos:
            with self.subTest(codigo=codigo):
                self.assertEqual(self.convocatoria.masters[codigo].puntua_idiomas, puntua_idiomas)
