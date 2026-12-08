# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class GalleryConfig(AppConfig):
    """Configuración de la aplicación 'gallery' (catálogo de destinos y reseñas)."""
    # Nombre técnico de la carpeta/app en Django
    name = 'gallery'
