# Importa requests para consumir la API REST externa con Autenticación Básica
import requests
# Importa configuración global de settings.py
from django.conf import settings
# Importa Paginator para dividir los destinos en páginas
from django.core.paginator import Paginator
# Importa la excepción Http404 para lanzar errores de recurso no encontrado
from django.http import Http404
# Importa get_object_or_404 para buscar por ID o lanzar 404 automáticamente, y render para mostrar el HTML
from django.shortcuts import get_object_or_404, render

# Importa la vista personalizada error_404 desde nuestra app 'errors'
from errors.views import error_404
# Importa los 3 modelos relacionados de la app gallery
from .models import Categoria, Destino, Zona

# Constante que define cuántos destinos se muestran por cada página
DESTINOS_POR_PAGINA = 5


def gallery(request):
    """Vista de galería con filtrado por etiquetas vía GET, control de error 404 y paginación."""
    # Obtiene todos los destinos optimizando las consultas ForeignKey ('zona') y ManyToMany ('categorias')
    destinos = Destino.objects.select_related('zona').prefetch_related('categorias')
    # Obtiene todas las categorías para mostrarlas como botones de filtro en la plantilla
    categorias = Categoria.objects.all()
    # Obtiene todas las zonas geográficas para mostrarlas como botones de filtro en la plantilla
    zonas = Zona.objects.all()

    # Captura el parámetro 'categoria' enviado en la URL por método GET (ej: ?categoria=1)
    categoria_id = request.GET.get('categoria')
    # Captura el parámetro 'zona' enviado en la URL por método GET (ej: ?zona=2)
    zona_id = request.GET.get('zona')
    # Variables para recordar qué categoría o zona está activa actualmente en el filtro
    categoria_actual = None
    zona_actual = None

    try:
        # Si el usuario envió el parámetro 'categoria' por método GET:
        if categoria_id is not None:
            try:
                # Convierte el ID a entero y busca la categoría en la BD; si no existe, lanza Http404
                categoria_actual = get_object_or_404(Categoria, pk=int(categoria_id))
            except (ValueError, TypeError) as exc:
                # Si el parámetro no es un número (ej: ?categoria=abc), lanza Http404
                raise Http404('El parámetro de categoría ingresado no es válido.') from exc

            # Filtra los destinos que contengan la categoría seleccionada sin duplicados
            destinos = destinos.filter(categorias=categoria_actual).distinct()
            # Si la categoría existe pero no tiene ningún destino asociado, lanza Http404
            if not destinos.exists():
                raise Http404('No se encontraron destinos para la categoría indicada.')

        # Si el usuario envió el parámetro 'zona' por método GET:
        if zona_id is not None:
            try:
                # Convierte el ID a entero y busca la zona en la BD; si no existe, lanza Http404
                zona_actual = get_object_or_404(Zona, pk=int(zona_id))
            except (ValueError, TypeError) as exc:
                # Si el parámetro no es un número (ej: ?zona=xyz), lanza Http404
                raise Http404('El parámetro de zona ingresado no es válido.') from exc

            # Filtra los destinos que pertenecen a la zona geográfica seleccionada
            destinos = destinos.filter(zona=zona_actual)
            # Si la zona no tiene destinos asociados, lanza Http404
            if not destinos.exists():
                raise Http404('No se encontraron destinos para la zona indicada.')
    except Http404 as exc:
        # Si ocurrió cualquier error 404 al filtrar, delega la respuesta a la app 'errors' con status=404
        return error_404(request, exception=exc, mensaje=str(exc))

    # Crea el paginador dividiendo la lista de destinos de 5 en 5
    paginator = Paginator(destinos, DESTINOS_POR_PAGINA)
    # Obtiene el número de página actual desde el parámetro GET (?page=...)
    page_number = request.GET.get('page')
    # Obtiene los objetos correspondientes a la página solicitada
    destinos_paginados = paginator.get_page(page_number)

    # --- INICIO DE CONEXIÓN A LA API EXTERNA ---
    # Lista vacía donde guardaremos los destinos que nos devuelva la API
    api_destinos = []
    # Bandera (Verdadero/Falso) para saber si la API respondió correctamente
    api_disponible = False
    # Variable para guardar un mensaje de error amigable si algo falla al conectar
    api_error = None
    # Lee la URL de la API desde settings.py (o usa la dirección local si no está configurada)
    api_url = getattr(settings, 'API_DESTINOS_URL', 'http://127.0.0.1:8001/api/destinos/')
    # Lee el usuario de la API desde settings.py
    api_user = getattr(settings, 'API_BASIC_USER', 'api_user')
    # Lee la contraseña de la API desde settings.py
    api_password = getattr(settings, 'API_BASIC_PASSWORD', 'api_password123')

    # Intentamos conectarnos a la API; usamos try/except para que la página no se caiga si la API está apagada
    try:
        # Hace una petición GET (pedir datos) a la URL, enviando usuario/contraseña y esperando máximo 3 segundos
        respuesta = requests.get(
            api_url,
            auth=(api_user, api_password),
            timeout=3,
        )
        # El código HTTP 200 significa "OK, todo salió bien"
        if respuesta.status_code == 200:
            # Convierte el texto JSON que devolvió la API en una lista de Python que podemos usar en el HTML
            api_destinos = respuesta.json()
            # Marcamos que la API sí está disponible para mostrar las tarjetas en la plantilla
            api_disponible = True
        else:
            # Si respondió con otro código (ej: 401 contraseña incorrecta o 404 no encontrado), guardamos el aviso
            api_error = f'La API respondió con estado HTTP {respuesta.status_code}.'
    except requests.RequestException:
        # Si no hubo internet, la API estaba apagada o tardó más de 3 segundos, capturamos el error aquí
        api_error = 'No se pudo conectar con la API en este momento. Verifique que esté ejecutándose.'

    # Diccionario de contexto: aquí metemos todas las variables que queremos enviar al archivo gallery.html
    context = {
        'destinos': destinos_paginados,       # Los destinos de nuestra base de datos (ya paginados)
        'categorias': categorias,             # Lista de categorías para los botones de filtro
        'zonas': zonas,                       # Lista de zonas para los botones de filtro
        'categoria_actual': categoria_actual, # Categoría elegida actualmente (o None si no hay)
        'zona_actual': zona_actual,           # Zona elegida actualmente (o None si no hay)
        'api_destinos': api_destinos,         # Lista de destinos traídos desde la API externa
        'api_disponible': api_disponible,     # True si la API funcionó, False si falló
        'api_error': api_error,               # Texto del error (solo si algo salió mal)
    }
    # Renderiza la plantilla gallery/gallery.html con los datos filtrados y paginados
    return render(request, 'gallery/gallery.html', context)



