"""
Configuración ASGI para el proyecto practica.

Expone la variable ``application`` para servidores web modernos (asíncronos).
"""

# Importa os para manejar variables de entorno
import os

# Importa la función de Django que crea la aplicación ASGI
from django.core.asgi import get_asgi_application

# Indica dónde está el archivo settings.py del proyecto si no se ha definido antes
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'practica.settings')

# Crea el objeto principal de la aplicación web para que el servidor ASGI lo pueda ejecutar
application = get_asgi_application()
