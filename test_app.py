import unittest

from app import app

class PruebasProcesar(unittest.TestCase):
    def setUp(self):
        self.cliente = app.test_client()

    def test_datos_validados (self):
        respuesta = self.cliente.post("/procesar",json={"valores":[2,4,6]})
        self.assertEqual(respuesta.status_code,200)
        self.assertEqual(respuesta.get_json(),{"cantidad":3,"promedio":4})

    def test_lista_vacia (self):
        respuesta = self.cliente.post("/procesar", json={"valores": []})
        self.assertEqual(respuesta.status_code, 400)

if __name__ == "__main__":
    unittest.main(verbosity=2)
