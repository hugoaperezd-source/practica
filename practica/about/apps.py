# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class AboutConfig(AppConfig):
    """Configuración de la aplicación 'about' (página Acerca de nosotros)."""
    # Nombre técnico de la carpeta/app en Django
    name = 'about'
