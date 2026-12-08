# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class CoreConfig(AppConfig):
    """Configuración de la aplicación 'core' (página principal / inicio)."""
    # Nombre técnico de la carpeta/app en Django
    name = 'core'
