"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto, solicitar_email
from negocio import (
    get_comments, get_comment_by_id, post_comment, update_comment, delete_comment,
)
from negocio.negocio_comments import COLUMNAS, fila_comment
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_comment():
    return solicitar_entero('Ingrese ID del comentario', 1, 500)


def _solicitar_datos_comment():
    """Pide los campos de un comentario."""
    id_post = solicitar_entero('Ingrese ID de la publicación', 1, 100)
    nombre = solicitar_texto('Nombre')
    email = solicitar_email('Email')
    contenido = solicitar_texto('Comentario')
    return id_post, nombre, email, contenido


def obtener_comments():
    """Muestra todos los comentarios en una tabla."""
    mostrar_tabla(get_comments(nueva_tabla()))


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    comment = get_comment_by_id(_solicitar_id_comment())
    if comment:
        mostrar_objeto(COLUMNAS, fila_comment(comment))


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    post_comment(*_solicitar_datos_comment())


def actualizar_comment():
    """Solicita un ID y los nuevos datos del comentario."""
    id_comment = _solicitar_id_comment()
    update_comment(id_comment, *_solicitar_datos_comment())


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    delete_comment(_solicitar_id_comment())
