import unittest
from contactos import Contacto, AgendaContactos

class TestAgendaContactos(unittest.TestCase):
    def setUp(self):
        self.agenda = AgendaContactos()
        self.contacto = Contacto(
            "Camila", "569123456", "camila@mail.com", "Calle Concepcion 123"
        )
        self.agenda.agregar_contacto(self.contacto)

    def test_agregar_contacto(self):
        self.assertEqual(len(self.agenda.contactos), 1)

    def test_buscar_contacto(self):
        contacto = self.agenda.buscar_por_nombre("Camila")
        self.assertIsNotNone(contacto)

    def test_editar_contacto(self):
        resultado = self.agenda.editar_contacto(
            "Camila", "569654321", "nuevo@mail.com", "Calle nueva 123"
        )
        self.assertTrue(resultado)

    def test_eliminar_contacto(self):
        resultado = self.agenda.eliminar_contacto("Camila")
        self.assertTrue(resultado)

if __name__ == "__main__":
    unittest.main()