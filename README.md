# Proyecto: API JSONPlaceholder

Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com),
una API pública de prueba, y permite usar GET, POST, PUT y DELETE sobre seis grupos de datos:
`posts`, `comments`, `albums`, `photos`, `todos` y `users`.

## Ejecutar

```bash
python -m pip install -r requirements.txt
python main.py
```

## Estructura

| Carpeta o archivo | Responsabilidad |
| --- | --- |
| `auxiliares/` | URLs, opciones del menú y validación de datos ingresados. |
| `negocio/` | Solicitudes HTTP (`peticiones.py`) y un módulo por recurso. |
| `presentación/` | Menús, tablas y un módulo de pantallas por recurso. |
| `main.py` | Inicia la aplicación. |

## Operaciones de cada grupo

| Opción | Método | Operación |
| --- | --- | --- |
| 1 | GET | Muestra todos los objetos. |
| 2 | GET | Muestra un objeto según su ID. |
| 3 | POST | Crea un objeto. |
| 4 | PUT | Actualiza un objeto. |
| 5 | DELETE | Elimina un objeto. |
| 6 | — | Vuelve al menú principal. |

| Grupo | Campos | Rango de ID |
| --- | --- | --- |
| `posts` | userId, id, title, body | 1-100 |
| `comments` | postId, id, name, email, body | 1-500 |
| `albums` | userId, id, title | 1-100 |
| `photos` | albumId, id, title, url, thumbnailUrl | 1-5000 |
| `todos` | userId, id, title, completed (Sí/No) | 1-200 |
| `users` | id, name, username, email, address, phone, website, company | 1-10 |

En `users`, la dirección (`address`, con `geo`) y la empresa (`company`) se piden y se envían
como objetos anidados, y en la tabla se muestran resumidos.

## Validaciones

- Los ID deben ser números enteros dentro del rango de cada recurso.
- Los textos no pueden quedar vacíos; el email y las URL se revisan por formato.
- Se acepta cualquier respuesta HTTP 2xx como exitosa.
- Los errores de la API y de conexión se informan sin cerrar el programa.

JSONPlaceholder simula los cambios: POST, PUT y DELETE responden correctamente,
pero no quedan guardados.
