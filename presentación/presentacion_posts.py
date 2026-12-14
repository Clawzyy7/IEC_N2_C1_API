"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto
from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post
from negocio.negocio_posts import COLUMNAS, fila_post
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_post():
    return solicitar_entero('Ingrese ID de la publicación', 1, 100)


def _solicitar_datos_post():
    """Pide los campos de una publicación."""
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, 10)
    titulo = solicitar_texto('Título de la publicación')
    contenido = solicitar_texto('Contenido de la publicación')
    return id_usuario, titulo, contenido


def obtener_posts():
    """Muestra todas las publicaciones en una tabla."""
    mostrar_tabla(get_posts(nueva_tabla()))


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    post = get_post_by_id(_solicitar_id_post())
    if post:
        mostrar_objeto(COLUMNAS, fila_post(post))


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    post_posts(*_solicitar_datos_post())


def actualizar_post():
    """Solicita un ID y los nuevos datos de la publicación."""
    id_post = _solicitar_id_post()
    update_post(id_post, *_solicitar_datos_post())


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    delete_post(_solicitar_id_post())
