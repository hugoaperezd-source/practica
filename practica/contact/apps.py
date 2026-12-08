# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class ContactConfig(AppConfig):
    """Configuración de la aplicación 'contact' (formulario de contacto)."""
    # Nombre técnico de la carpeta/app en Django
    name = 'contact'
