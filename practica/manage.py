#!/usr/bin/env python
"""Utilidad de línea de comandos de Django para ejecutar tareas administrativas (como runserver o migrate)."""
# Importa os para manejar variables de entorno del sistema operativo
import os
# Importa sys para leer los argumentos que escribes en la terminal (ej: "runserver")
import sys


def main():
    """Función principal que arranca los comandos de administración de Django."""
    # Le dice a Django cuál es el archivo de configuración del proyecto (practica/settings.py)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'practica.settings')
    try:
        # Intenta importar la herramienta de Django que ejecuta comandos desde la terminal
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si Django no está instalado o no activaste tu entorno virtual (conda/venv), muestra este error
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Ejecuta el comando que escribiste en la terminal (guardado en sys.argv)
    execute_from_command_line(sys.argv)


# Si este archivo se ejecuta directamente desde la terminal (python manage.py ...), llama a main()
if __name__ == '__main__':
    main()
