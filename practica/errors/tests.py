# Importa TestCase para crear pruebas automáticas de Django
from django.test import TestCase
# Importa reverse para obtener la URL real a partir de su nombre (ej: 'gallery')
from django.urls import reverse


class Error404HandlingTests(TestCase):
    """Pruebas automáticas para verificar que el error 404 funcione bien en los filtros GET."""

    def test_filtro_categoria_inexistente_retorna_404(self):
        # Simula que un usuario entra a /gallery/?categoria=9999 (un ID que no existe)
        response = self.client.get(reverse('gallery'), {'categoria': 9999})
        # Comprueba que el servidor responda con código HTTP 404 (No encontrado)
        self.assertEqual(response.status_code, 404)

    def test_filtro_parametro_no_numerico_retorna_404(self):
        # Simula que un usuario escribe texto en vez de número: /gallery/?categoria=invalido
        response = self.client.get(reverse('gallery'), {'categoria': 'invalido'})
        # Comprueba que el servidor responda con código HTTP 404 (No encontrado)
        self.assertEqual(response.status_code, 404)
