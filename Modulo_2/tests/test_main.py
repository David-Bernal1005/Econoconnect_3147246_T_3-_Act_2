import sys
import os

# Agregar la carpeta raíz del proyecto al sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from datetime import date

from main import editar_Noticia as editar_noticia_func
from models.Noticias import NoticiaUpdate


class TestEditarNoticia(unittest.TestCase):
    def test_editar_noticia_unit(self):
        # Crear el objeto con los datos de actualización
        dato = NoticiaUpdate(
            titulo="Unit test editado",
            resumen="Resumen unit test",
            enlace="https://ejemplo.com/unit",
            fecha_publicacion=date(2025, 9, 21),
            id_categoria=10,
            id_fuente=20,
            url_imagen="https://ejemplo.com/unit.jpg"
        )

        # Ejecutar la función directamente (unit test)
        result = editar_noticia_func(1, dato)

        # Validaciones
        self.assertEqual(result["noticia"]["titulo"], "Unit test editado")
        self.assertEqual(result["noticia"]["id_categoria"], 10)
        self.assertTrue(result["noticia"]["editado"])


if __name__ == "__main__":
    unittest.main()

