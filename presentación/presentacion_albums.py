"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto
from negocio import get_albums, get_album_by_id, post_album, update_album, delete_album
from negocio.negocio_albums import COLUMNAS, fila_album
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_album():
    return solicitar_entero('Ingrese ID del álbum', 1, 100)


def _solicitar_datos_album():
    """Pide los campos de un álbum."""
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, 10)
    titulo = solicitar_texto('Título del álbum')
    return id_usuario, titulo


def obtener_albums():
    """Muestra todos los álbumes en una tabla."""
    mostrar_tabla(get_albums(nueva_tabla()))


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    album = get_album_by_id(_solicitar_id_album())
    if album:
        mostrar_objeto(COLUMNAS, fila_album(album))


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    post_album(*_solicitar_datos_album())


def actualizar_album():
    """Solicita un ID y los nuevos datos del álbum."""
    id_album = _solicitar_id_album()
    update_album(id_album, *_solicitar_datos_album())


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    delete_album(_solicitar_id_album())
