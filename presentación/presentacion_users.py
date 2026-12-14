"""Interfaz de usuario para las operaciones disponibles sobre users."""

from auxiliares.validaciones import solicitar_entero, solicitar_texto, solicitar_email
from negocio import get_users, get_user_by_id, post_user, update_user, delete_user
from negocio.negocio_users import COLUMNAS, fila_user
from presentación.tablas import nueva_tabla, mostrar_tabla, mostrar_objeto


def _solicitar_id_user():
    return solicitar_entero('Ingrese ID del usuario', 1, 10)


def _solicitar_datos_user():
    """Pide los campos de un usuario, incluidos dirección y empresa."""
    user = {
        'name': solicitar_texto('Nombre completo'),
        'username': solicitar_texto('Nombre de usuario'),
        'email': solicitar_email('Email'),
    }
    print('--- Dirección ---')
    user['address'] = {
        'street': solicitar_texto('Calle'),
        'suite': solicitar_texto('Número o departamento'),
        'city': solicitar_texto('Ciudad'),
        'zipcode': solicitar_texto('Código postal'),
        'geo': {
            'lat': solicitar_texto('Latitud'),
            'lng': solicitar_texto('Longitud'),
        },
    }
    user['phone'] = solicitar_texto('Teléfono')
    user['website'] = solicitar_texto('Sitio web')
    print('--- Empresa ---')
    user['company'] = {
        'name': solicitar_texto('Nombre de la empresa'),
        'catchPhrase': solicitar_texto('Eslogan'),
        'bs': solicitar_texto('Giro o rubro'),
    }
    return user


def obtener_users():
    """Muestra todos los usuarios en una tabla."""
    mostrar_tabla(get_users(nueva_tabla()))


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    user = get_user_by_id(_solicitar_id_user())
    if user:
        mostrar_objeto(COLUMNAS, fila_user(user))


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    post_user(_solicitar_datos_user())


def actualizar_user():
    """Solicita un ID y los nuevos datos del usuario."""
    id_user = _solicitar_id_user()
    update_user(id_user, _solicitar_datos_user())


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    delete_user(_solicitar_id_user())
