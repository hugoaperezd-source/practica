# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class CorporativoConfig(AppConfig):
    """Configuración de la aplicación 'corporativo'."""
    # Tipo de ID automático (número entero grande) para los modelos de esta app
    default_auto_field = 'django.db.models.BigAutoField'
    # Nombre técnico de la carpeta/app en Django
    name = 'corporativo'
    # Nombre bonito que aparece como título en el panel de administración (/admin)
    verbose_name = 'Información Corporativa y Ecoturismo'
