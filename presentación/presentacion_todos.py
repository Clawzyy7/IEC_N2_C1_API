"""Interfaz de usuario para las operaciones disponibles sobre todos (tareas)."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto, solicitar_si_no
from negocio import get_todos, get_todo_by_id, post_todo, update_todo, delete_todo
from negocio.negocio_todos import COLUMNAS, fila_todo
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_todo():
    return solicitar_entero('Ingrese ID de la tarea', 1, 200)


def _solicitar_datos_todo():
    """Pide los campos de una tarea."""
    id_usuario = solicitar_entero('Ingrese ID de usuario', 1, 10)
    titulo = solicitar_texto('Título de la tarea')
    completada = solicitar_si_no('¿Está completada?')
    return id_usuario, titulo, completada


def obtener_todos():
    """Muestra todas las tareas en una tabla."""
    mostrar_tabla(get_todos(nueva_tabla()))


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    todo = get_todo_by_id(_solicitar_id_todo())
    if todo:
        mostrar_objeto(COLUMNAS, fila_todo(todo))


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    post_todo(*_solicitar_datos_todo())


def actualizar_todo():
    """Solicita un ID y los nuevos datos de la tarea."""
    id_todo = _solicitar_id_todo()
    update_todo(id_todo, *_solicitar_datos_todo())


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    delete_todo(_solicitar_id_todo())
