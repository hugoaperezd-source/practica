# Importa TestCase para crear pruebas automáticas de Django
from django.test import TestCase

# Importa el formulario ContactForm desde el mismo directorio para probarlo
from .forms import ContactForm


class ContactFormTests(TestCase):
    """Pruebas unitarias para verificar que las validaciones y seguridad de ContactForm funcionen."""

    def test_formulario_valido(self):
        # Crea un formulario simulado con todos los datos correctos
        form = ContactForm(data={
            'nombre': 'Juan Pérez',
            'email': 'juan.perez@correo.cl',
            'telefono': '+56987654321',
            'motivo': 'rutas',
            'mensaje': 'Hola, me gustaría consultar por las rutas de senderismo en el sur.',
        })
        # Comprueba que el formulario sea aceptado como válido (True)
        self.assertTrue(form.is_valid())

    def test_validacion_campos_invalidos_y_seguridad_xss(self):
        # Crea un formulario simulado con datos malos a propósito (números en nombre, correo malo, código <script>, etc.)
        form = ContactForm(data={
            'nombre': 'Juan123',
            'email': 'correo-invalido',
            'telefono': '12345',
            'motivo': '',
            'mensaje': '<script>alert("xss")</script> texto corto',
        })
        # Comprueba que el formulario sea rechazado (False)
        self.assertFalse(form.is_valid())
        # Verifica que cada uno de los 5 campos haya generado su respectivo mensaje de error
        self.assertIn('nombre', form.errors)
        self.assertIn('email', form.errors)
        self.assertIn('telefono', form.errors)
        self.assertIn('motivo', form.errors)
        self.assertIn('mensaje', form.errors)

