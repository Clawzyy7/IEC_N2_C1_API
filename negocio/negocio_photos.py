"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import photos_url
from negocio import peticiones

COLUMNAS = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']


def fila_photo(photo):
    """Convierte una foto en una fila de la tabla."""
    return [photo.get('id'), photo.get('albumId'), photo.get('title'),
            photo.get('url'), photo.get('thumbnailUrl')]


def get_photos(tabla: PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 45
    for photo in peticiones.obtener_todos(photos_url, 'fotos'):
        tabla.add_row(fila_photo(photo))
    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    return peticiones.obtener_por_id(photos_url, photo_id, 'la foto')


def post_photo(album_id, title, url, thumbnail_url):
    """Crea una foto dentro del álbum indicado."""
    photo = {'albumId': album_id, 'title': title, 'url': url,
             'thumbnailUrl': thumbnail_url}
    return peticiones.crear(photos_url, photo, 'la foto')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    photo = {'id': photo_id, 'albumId': album_id, 'title': title, 'url': url,
             'thumbnailUrl': thumbnail_url}
    return peticiones.actualizar(photos_url, photo_id, photo, 'la foto')


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    return peticiones.eliminar(photos_url, photo_id, 'la foto')
