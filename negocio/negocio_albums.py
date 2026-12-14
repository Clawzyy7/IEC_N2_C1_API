"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import albums_url
from negocio import peticiones

COLUMNAS = ['Id', 'Id Usuario', 'Título']


def fila_album(album):
    """Convierte un álbum en una fila de la tabla."""
    return [album.get('id'), album.get('userId'), album.get('title')]


def get_albums(tabla: PrettyTable):
    """Carga los álbumes en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 60
    for album in peticiones.obtener_todos(albums_url, 'álbumes'):
        tabla.add_row(fila_album(album))
    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    return peticiones.obtener_por_id(albums_url, album_id, 'el álbum')


def post_album(user_id, title):
    """Crea un álbum asociado al usuario indicado."""
    album = {'userId': user_id, 'title': title}
    return peticiones.crear(albums_url, album, 'el álbum')


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente."""
    album = {'id': album_id, 'userId': user_id, 'title': title}
    return peticiones.actualizar(albums_url, album_id, album, 'el álbum')


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    return peticiones.eliminar(albums_url, album_id, 'el álbum')
