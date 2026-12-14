"""Impresión de tablas, común a todas las pantallas."""

from prettytable import PrettyTable, HRuleStyle


def nueva_tabla():
    """Crea una tabla con líneas entre las filas."""
    return PrettyTable(hrules=HRuleStyle.ALL)


def mostrar_tabla(tabla):
    """Imprime la tabla solo si tiene datos."""
    if tabla.rows:
        print(tabla)


def mostrar_objeto(columnas, fila):
    """Imprime un único objeto en una tabla."""
    tabla = nueva_tabla()
    tabla.field_names = columnas
    tabla.max_width = 30
    tabla.add_row(fila)
    print(tabla)
