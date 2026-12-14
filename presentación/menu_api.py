"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación import presentacion_posts as posts
from presentación import presentacion_comments as comments
from presentación import presentacion_albums as albums
from presentación import presentacion_photos as photos
from presentación import presentacion_todos as todos
from presentación import presentacion_users as users

OPERACIONES = ('GET (todos)', 'GET por ID', 'POST', 'PUT', 'DELETE')


def _menu_operaciones(grupo, funciones):
    """Muestra el submenú de un grupo hasta que se elija volver.

    Las funciones deben venir en el mismo orden que OPERACIONES.
    """
    acciones = {
        str(numero): (metodo, funcion)
        for numero, (metodo, funcion) in enumerate(zip(OPERACIONES, funciones), start=1)
    }

    while True:
        print(f'\n=== Operaciones de {grupo} ===')
        for opcion, (metodo, _) in acciones.items():
            print(f'{opcion}. {metodo}')
        print('6. Volver al menú principal')

        seleccion = input('Seleccione una operación [1-6]: ').strip()
        if seleccion == '6':
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print('Opción no válida. Intente nuevamente.')


def menu_posts():
    _menu_operaciones('posts', (
        posts.obtener_posts, posts.obtener_post_por_id, posts.crear_post,
        posts.actualizar_post, posts.eliminar_post))


def menu_comments():
    _menu_operaciones('comments', (
        comments.obtener_comments, comments.obtener_comment_por_id,
        comments.crear_comment, comments.actualizar_comment,
        comments.eliminar_comment))


def menu_albums():
    _menu_operaciones('albums', (
        albums.obtener_albums, albums.obtener_album_por_id, albums.crear_album,
        albums.actualizar_album, albums.eliminar_album))


def menu_photos():
    _menu_operaciones('photos', (
        photos.obtener_photos, photos.obtener_photo_por_id, photos.crear_photo,
        photos.actualizar_photo, photos.eliminar_photo))


def menu_todos():
    _menu_operaciones('todos', (
        todos.obtener_todos, todos.obtener_todo_por_id, todos.crear_todo,
        todos.actualizar_todo, todos.eliminar_todo))


def menu_users():
    _menu_operaciones('users', (
        users.obtener_users, users.obtener_user_por_id, users.crear_user,
        users.actualizar_user, users.eliminar_user))


def menu_principal():
    """Permite elegir un grupo de datos y abre su submenú."""
    submenus = {
        'posts': menu_posts,
        'comments': menu_comments,
        'albums': menu_albums,
        'photos': menu_photos,
        'todos': menu_todos,
        'users': menu_users,
    }

    while True:
        print('\n=== Menú principal ===')
        for opcion, grupo in grupos.items():
            print(f'{opcion}. {grupo}')
        print('7. Salir')

        seleccion = input('Seleccione el grupo de datos [1-7]: ').strip()
        if seleccion == '7':
            print('Aplicación finalizada.')
            return
        if seleccion in grupos:
            submenus[grupos[seleccion]]()
        else:
            print('Opción no válida. Intente nuevamente.')
