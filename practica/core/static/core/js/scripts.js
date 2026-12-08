// Espera a que todo el HTML de la página termine de cargarse antes de ejecutar este código JavaScript
window.addEventListener('DOMContentLoaded', event => {

    // Función que achica o agranda la barra de navegación superior dependiendo de si bajaste en la página
    var navbarShrink = function () {
        // Busca en la página el elemento de la barra de menú que tiene el id="mainNav"
        const navbarCollapsible = document.body.querySelector('#mainNav');
        // Si no existe la barra en esta página, no hace nada y sale de la función
        if (!navbarCollapsible) {
            return;
        }
        // Si el usuario está arriba del todo (scroll = 0), quita la clase que la achica
        if (window.scrollY === 0) {
            navbarCollapsible.classList.remove('navbar-shrink')
        } else {
            // Si el usuario bajó un poco, agrega la clase 'navbar-shrink' para hacerla más compacta
            navbarCollapsible.classList.add('navbar-shrink')
        }
    };

    // Ejecuta la función una vez apenas carga la página
    navbarShrink();

    // Vuelve a ejecutar la función cada vez que el usuario mueve la rueda del mouse (hace scroll)
    document.addEventListener('scroll', navbarShrink);

    // Variable para recordar en qué altura de la página estábamos antes de mover el scroll
    let lastScrollTop = 0;
    // Busca nuevamente la barra de menú por su id="mainNav"
    const navbar = document.getElementById('mainNav');

    // Escucha cada movimiento de scroll para ocultar la barra al bajar y mostrarla al subir
    window.addEventListener('scroll', function() {
        // Si no hay barra de menú, sale sin hacer nada
        if (!navbar) return;
        // Calcula cuántos píxeles ha bajado el usuario desde arriba del todo
        let scrollTop = window.pageYOffset || document.documentElement.scrollTop;

        // Si el usuario está bajando (scrollTop > lastScrollTop) y ya bajó más de 100 píxeles:
        if (scrollTop > lastScrollTop && scrollTop > 100) {
            // Agrega la clase 'nav-hidden' para esconder la barra y que no estorbe al leer
            navbar.classList.add('nav-hidden');
        } else {
            // Si el usuario está subiendo, quita 'nav-hidden' para que la barra vuelva a aparecer
            navbar.classList.remove('nav-hidden');
        }
        // Guarda la posición actual para compararla en el próximo movimiento (evita negativos en celulares)
        lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
    });

    // Activa el efecto "ScrollSpy" de Bootstrap (resalta en el menú la sección que estás viendo)
    const mainNav = document.body.querySelector('#mainNav');
    if (mainNav) {
        new bootstrap.ScrollSpy(document.body, {
            target: '#mainNav',
            rootMargin: '0px 0px -40%',
        });
    };

    // En celulares, cierra automáticamente el menú hamburguesa cuando haces clic en un enlace
    const navbarToggler = document.body.querySelector('.navbar-toggler');
    // Obtiene todos los enlaces que están dentro del menú colapsable
    const responsiveNavItems = [].slice.call(
        document.querySelectorAll('#navbarResponsive .nav-link')
    );
    // A cada enlace del menú le agrega un evento al hacer clic:
    responsiveNavItems.map(function (responsiveNavItem) {
        responsiveNavItem.addEventListener('click', () => {
            // Si el botón hamburguesa está visible (pantalla chica), simula un clic en él para cerrar el menú
            if (window.getComputedStyle(navbarToggler).display !== 'none') {
                navbarToggler.click();
            }
        });
    });
});