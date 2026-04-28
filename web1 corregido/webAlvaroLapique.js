// 1. Campo de búsqueda 

const inputBusqueda = document.querySelector("#idBusqueda");
inputBusqueda.addEventListener("input", escribirBusqueda);

let videoElement = null;
function escribirBusqueda() {
    console.log("El usuario esta escribiendo");
    console.log("Texto:", inputBusqueda.value);
}


// 2. Botón de búsqueda dentro del formulario 


// 3. Botón Comprar ahora
const buyNowButtonSelector = '.buy-btn'; 

// 4. Botón Añadir a favoritos
const addToFavoritesButtonSelector = '.fav-btn'; 

// 5. Botón Siguiente del visor 3D
const next3DButtonSelector = '.viewer-container .nav-buttons .next-btn';

// 6. Botón de una obra del grid
const gridItemButtonSelector = '.grid-item button';

// 7. Botón "Siguiente" artista 
const nextArtistButtonSelector = '.artist-navigation .next-btn';

// 8. Botón del nombre del artista
const artistNameButtonSelector = '.artist-name-btn';

// 9. Checkbox de términos y condiciones
const termsCheckboxSelector = '#idAcceptorMinos'; 

// 10. Botón de envío del formulario de colaboración
const submitCollaborationButtonSelector = '.submit-btn';