"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto, solicitar_url
from negocio import get_photos, get_photo_by_id, post_photo, update_photo, delete_photo
from negocio.negocio_photos import COLUMNAS, fila_photo
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_photo():
    return solicitar_entero('Ingrese ID de la foto', 1, 5000)


def _solicitar_datos_photo():
    """Pide los campos de una foto."""
    id_album = solicitar_entero('Ingrese ID del álbum', 1, 100)
    titulo = solicitar_texto('Título de la foto')
    url = solicitar_url('URL de la imagen')
    miniatura = solicitar_url('URL de la miniatura')
    return id_album, titulo, url, miniatura


def obtener_photos():
    """Muestra todas las fotos en una tabla."""
    mostrar_tabla(get_photos(nueva_tabla()))


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    photo = get_photo_by_id(_solicitar_id_photo())
    if photo:
        mostrar_objeto(COLUMNAS, fila_photo(photo))


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    post_photo(*_solicitar_datos_photo())


def actualizar_photo():
    """Solicita un ID y los nuevos datos de la foto."""
    id_photo = _solicitar_id_photo()
    update_photo(id_photo, *_solicitar_datos_photo())


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    delete_photo(_solicitar_id_photo())
