"""Operaciones de negocio para el recurso todos (tareas) de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import todos_url
from negocio import peticiones

COLUMNAS = ['Id', 'Id Usuario', 'Título', 'Completada']


def fila_todo(todo):
    """Convierte una tarea en una fila; el booleano se muestra como Sí/No."""
    completada = 'Sí' if todo.get('completed') else 'No'
    return [todo.get('id'), todo.get('userId'), todo.get('title'), completada]


def get_todos(tabla: PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 60
    for todo in peticiones.obtener_todos(todos_url, 'tareas'):
        tabla.add_row(fila_todo(todo))
    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    return peticiones.obtener_por_id(todos_url, todo_id, 'la tarea')


def post_todo(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado."""
    todo = {'userId': user_id, 'title': title, 'completed': completed}
    return peticiones.crear(todos_url, todo, 'la tarea')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    todo = {'id': todo_id, 'userId': user_id, 'title': title, 'completed': completed}
    return peticiones.actualizar(todos_url, todo_id, todo, 'la tarea')


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    return peticiones.eliminar(todos_url, todo_id, 'la tarea')
