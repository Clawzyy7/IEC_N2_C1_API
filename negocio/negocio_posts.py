"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import posts_url
from negocio import peticiones

COLUMNAS = ['Id', 'Id Usuario', 'Título', 'Contenido']


def fila_post(post):
    """Convierte una publicación en una fila de la tabla."""
    return [post.get('id'), post.get('userId'), post.get('title'), post.get('body')]


def get_posts(tabla: PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 50
    for post in peticiones.obtener_todos(posts_url, 'publicaciones'):
        tabla.add_row(fila_post(post))
    return tabla


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""
    return peticiones.obtener_por_id(posts_url, post_id, 'la publicación')


def post_posts(user_id, title, body):
    """Crea una publicación asociada al usuario indicado."""
    post = {'userId': user_id, 'title': title, 'body': body}
    return peticiones.crear(posts_url, post, 'la publicación')


def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""
    post = {'id': post_id, 'userId': user_id, 'title': title, 'body': body}
    return peticiones.actualizar(posts_url, post_id, post, 'la publicación')


def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    return peticiones.eliminar(posts_url, post_id, 'la publicación')
