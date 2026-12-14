"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import comments_url
from negocio import peticiones

COLUMNAS = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Comentario']


def fila_comment(comment):
    """Convierte un comentario en una fila de la tabla."""
    return [comment.get('id'), comment.get('postId'), comment.get('name'),
            comment.get('email'), comment.get('body')]


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 40
    for comment in peticiones.obtener_todos(comments_url, 'comentarios'):
        tabla.add_row(fila_comment(comment))
    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    return peticiones.obtener_por_id(comments_url, comment_id, 'el comentario')


def post_comment(post_id, name, email, body):
    """Crea un comentario en la publicación indicada."""
    comment = {'postId': post_id, 'name': name, 'email': email, 'body': body}
    return peticiones.crear(comments_url, comment, 'el comentario')


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    comment = {'id': comment_id, 'postId': post_id, 'name': name,
               'email': email, 'body': body}
    return peticiones.actualizar(comments_url, comment_id, comment, 'el comentario')


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    return peticiones.eliminar(comments_url, comment_id, 'el comentario')
