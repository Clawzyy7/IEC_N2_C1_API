"""Envío de solicitudes HTTP y revisión de respuestas, común a todos los recursos."""

import requests

TIEMPO_ESPERA = 10  # segundos


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa (2xx)."""
    return 200 <= respuesta.status_code < 300


def _enviar(metodo, url, datos=None):
    """Envía la solicitud y devuelve el JSON de la respuesta.

    Devuelve None, después de informar el motivo, si falla la conexión,
    el código no es 2xx o la respuesta no es un JSON válido.
    """
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=TIEMPO_ESPERA)
        if not respuesta_exitosa(respuesta):
            print(f'Error de la API: código HTTP {respuesta.status_code}.')
            return None
        return respuesta.json() if respuesta.content else {}
    except ValueError:
        print('La API devolvió una respuesta que no es JSON.')
    except requests.RequestException as error:
        print(f'No se pudo conectar con la API ({type(error).__name__}).')
    return None


def obtener_todos(url, nombre):
    """GET de todos los objetos. Devuelve una lista (vacía si hay un error)."""
    datos = _enviar('GET', url)
    if datos is None:
        print(f'No se pudieron obtener los datos de {nombre}.')
        return []
    if not datos:
        print(f'La API no devolvió datos de {nombre}.')
        return []
    return datos


def obtener_por_id(url, id_objeto, nombre):
    """GET de un objeto. Devuelve un diccionario o None."""
    datos = _enviar('GET', f'{url}/{id_objeto}')
    if not datos:
        print(f'No se pudo obtener {nombre} con ID {id_objeto}.')
        return None
    return datos


def crear(url, datos, nombre):
    """POST de un objeto nuevo. Devuelve la respuesta de la API o None."""
    creado = _enviar('POST', url, datos)
    if creado is None:
        print(f'No se pudo crear {nombre}.')
    else:
        print(f'Creación de {nombre} realizada con éxito.')
        print(f'Respuesta de la API: {creado}')
    return creado


def actualizar(url, id_objeto, datos, nombre):
    """PUT sobre un objeto existente. Devuelve la respuesta de la API o None."""
    actualizado = _enviar('PUT', f'{url}/{id_objeto}', datos)
    if actualizado is None:
        print(f'No se pudo actualizar {nombre} con ID {id_objeto}.')
    else:
        print(f'Actualización de {nombre} realizada con éxito.')
        print(f'Respuesta de la API: {actualizado}')
    return actualizado


def eliminar(url, id_objeto, nombre):
    """DELETE de un objeto. Devuelve True si la API lo aceptó."""
    if _enviar('DELETE', f'{url}/{id_objeto}') is None:
        print(f'No se pudo eliminar {nombre} con ID {id_objeto}.')
        return False
    print(f'Eliminación de {nombre} con ID {id_objeto} realizada con éxito.')
    return True
