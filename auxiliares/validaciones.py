"""Funciones de ayuda para pedir y validar datos ingresados por teclado."""

import re


def solicitar_entero(mensaje, minimo, maximo):
    """Repite la pregunta hasta recibir un entero dentro del rango."""
    while True:
        try:
            numero = int(input(f'{mensaje} [{minimo}-{maximo}]: '))
        except ValueError:
            print('Ingrese un número entero válido.')
            continue

        if minimo <= numero <= maximo:
            return numero
        print(f'El número debe estar entre {minimo} y {maximo}.')


def solicitar_texto(mensaje):
    """Repite la pregunta hasta recibir un texto que no esté vacío."""
    while True:
        texto = input(f'{mensaje}: ').strip()
        if texto:
            return texto
        print('El dato no puede quedar vacío.')


def solicitar_email(mensaje):
    """Solicita un correo con el formato usuario@dominio.ext."""
    while True:
        email = solicitar_texto(mensaje)
        if re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):
            return email
        print('Ingrese un correo válido (ejemplo: nombre@correo.cl).')


def solicitar_url(mensaje):
    """Solicita una dirección web que comience con http:// o https://."""
    while True:
        url = solicitar_texto(mensaje)
        if re.fullmatch(r'https?://\S+', url):
            return url
        print('La URL debe comenzar con http:// o https:// y no tener espacios.')


def solicitar_si_no(mensaje):
    """Devuelve True si se responde "s" y False si se responde "n"."""
    while True:
        respuesta = input(f'{mensaje} [s/n]: ').strip().lower()
        if respuesta in ('s', 'n'):
            return respuesta == 's'
        print('Responda "s" para sí o "n" para no.')
