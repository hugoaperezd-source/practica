"""
Configuración WSGI para el proyecto practica.

Expone la variable ``application`` para servidores web tradicionales (síncronos, como Gunicorn o Apache).
"""

# Importa os para manejar variables de entorno
import os

# Importa la función de Django que crea la aplicación WSGI
from django.core.wsgi import get_wsgi_application

# Indica dónde está el archivo settings.py del proyecto si no se ha definido antes
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'practica.settings')

# Crea el objeto principal de la aplicación web para que el servidor WSGI lo pueda ejecutar
application = get_wsgi_application()
