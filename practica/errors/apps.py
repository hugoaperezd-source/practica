# Importa la clase base de Django para configurar una aplicación
from django.apps import AppConfig


class ErrorsConfig(AppConfig):
    """Configuración de la aplicación 'errors'."""
    # Tipo de ID automático (número entero grande) para los modelos de esta app
    default_auto_field = 'django.db.models.BigAutoField'
    # Nombre técnico de la carpeta/app en Django
    name = 'errors'
    # Nombre bonito que aparece en el panel de administración (/admin)
    verbose_name = 'Manejo de Errores'
