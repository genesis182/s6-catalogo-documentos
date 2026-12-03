import json
import unittest
from urllib.request import urlopen


class CatalogoApiTest(unittest.TestCase):
    def test_health_responde_http_200(self):
        with urlopen("http://127.0.0.1:5000/health", timeout=5) as respuesta:
            self.assertEqual(respuesta.status, 200)

    def test_filtrar_documentos_por_compras(self):
        url = "http://127.0.0.1:5000/api/documentos?categoria=Compras"
        with urlopen(url, timeout=5) as respuesta:
            documentos = json.load(respuesta)

        self.assertEqual(len(documentos), 1)
        self.assertEqual(documentos[0]["categoria"], "Compras")
        self.assertEqual(documentos[0]["titulo"], "Manual de compras")


if __name__ == "__main__":
    unittest.main(verbosity=2)