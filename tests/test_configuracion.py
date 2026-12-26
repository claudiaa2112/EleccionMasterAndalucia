import os
import unittest
from unittest.mock import patch

from kazoo.exceptions import NoNodeError

from master.configuracion import NIVEL_REGISTRO, SERVIDOR, nivel_registro


class TestNivelRegistro(unittest.TestCase):
    def test_sin_configurar_registra_desde_info(self):
        with patch.dict(os.environ, clear=True):
            self.assertEqual(nivel_registro(), "INFO")

    def test_lee_el_nivel_del_entorno(self):
        with patch.dict(os.environ, {NIVEL_REGISTRO: "DEBUG"}, clear=True):
            self.assertEqual(nivel_registro(), "DEBUG")

    def test_lee_el_nivel_del_servidor_antes_que_del_entorno(self):
        with patch.dict(os.environ, {SERVIDOR: "zookeeper:2181", NIVEL_REGISTRO: "DEBUG"}, clear=True), \
             patch("master.configuracion.KazooClient") as cliente:
            cliente.return_value.get.return_value = (b"ERROR", None)
            self.assertEqual(nivel_registro(), "ERROR")

    def test_si_el_servidor_no_tiene_el_nivel_usa_el_del_entorno(self):
        with patch.dict(os.environ, {SERVIDOR: "zookeeper:2181", NIVEL_REGISTRO: "DEBUG"}, clear=True), \
             patch("master.configuracion.KazooClient") as cliente:
            cliente.return_value.get.side_effect = NoNodeError
            self.assertEqual(nivel_registro(), "DEBUG")

    def test_si_el_servidor_no_contesta_usa_el_del_entorno(self):
        with patch.dict(os.environ, {SERVIDOR: "localhost:1", NIVEL_REGISTRO: "DEBUG"}, clear=True):
            self.assertEqual(nivel_registro(), "DEBUG")
