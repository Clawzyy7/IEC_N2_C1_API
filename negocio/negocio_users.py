"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import users_url
from negocio import peticiones

COLUMNAS = ['Id', 'Nombre', 'Usuario', 'Email', 'Dirección', 'Teléfono',
            'Sitio web', 'Empresa']


def fila_user(user):
    """Convierte un usuario en una fila, aplanando address y company."""
    direccion = user.get('address') or {}
    empresa = user.get('company') or {}
    partes = [direccion.get(campo) for campo in ('street', 'suite', 'city', 'zipcode')]
    return [user.get('id'), user.get('name'), user.get('username'), user.get('email'),
            ', '.join(parte for parte in partes if parte), user.get('phone'),
            user.get('website'), empresa.get('name')]


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    tabla.field_names = COLUMNAS
    tabla.max_width = 20
    for user in peticiones.obtener_todos(users_url, 'usuarios'):
        tabla.add_row(fila_user(user))
    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    return peticiones.obtener_por_id(users_url, user_id, 'el usuario')


def post_user(user):
    """Crea un usuario; recibe un diccionario con sus objetos anidados."""
    return peticiones.crear(users_url, user, 'el usuario')


def update_user(user_id, user):
    """Actualiza los datos de un usuario existente."""
    datos = {'id': user_id, **user}
    return peticiones.actualizar(users_url, user_id, datos, 'el usuario')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    return peticiones.eliminar(users_url, user_id, 'el usuario')
