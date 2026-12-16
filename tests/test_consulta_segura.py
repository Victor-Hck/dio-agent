import sqlite3
import unittest

from examples.consulta_segura import buscar_item


class TestConsultaSegura(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        self.addCleanup(self.conexao.close)
        self.conexao.execute("CREATE TABLE itens (rotulo TEXT PRIMARY KEY)")
        self.conexao.executemany(
            "INSERT INTO itens (rotulo) VALUES (?)",
            [("arquivo de teste",), ("frasco d'água",)],
        )

    def test_busca_comum(self):
        self.assertEqual(buscar_item(self.conexao, "arquivo de teste"), ("arquivo de teste",))

    def test_apostrofo_faz_parte_do_dado(self):
        self.assertEqual(buscar_item(self.conexao, "frasco d'água"), ("frasco d'água",))

    def test_registro_ausente(self):
        self.assertIsNone(buscar_item(self.conexao, "item ausente"))
