import csv
from matplotlib import *
from collections import namedtuple

FrecuenciaNombre = namedtuple('FrecuenciaNombre', 'año,nombre,frecuencia,genero')

def leer_frecuencias_nombres(fichero):
    with open(fichero, "r", encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)  # Saltar la cabecera
        registros = []
        for año, nombre, frecuencia, genero in lector:
            año=int(año)
            nombre=str(nombre)
            frecuencia=int(frecuencia)
            genero=str(genero)
            tupla = FrecuenciaNombre(año, nombre, frecuencia, genero)
            registros.append(tupla)
        return registros

def filtrar_por_genero(registros, genero):
    contador = 0
    for registro in registros:
        if registro.genero == genero:
            contador += 1
    return contador

def calcular_nombres(registros, genero=None):
    conjunto = set()
    for registro in registros:
        if genero is None or registro.genero == genero:
            conjunto.add(registro.nombre)
    return conjunto

def calcular_top_nombres_de_año(registros, año, n, genero=None):
    lista = []
    for registro in registros:
        if registro.año == año and (genero is None or registro.genero == genero):
            tupla = (registro.nombre, registro.frecuencia)
            lista.append(tupla)
    sorted_lista = sorted(lista, key=lambda x: x[1], reverse=True)
    return sorted_lista[:n]

def calcular_nombres_ambos_generos(registros):
    conjunto = set()
    for registro in registros:
        if registro.nombre in calcular_nombres(registros, "Hombre") and registro.nombre in calcular_nombres(registros, "Mujer"):
            conjunto.add(registro.nombre)
    return conjunto

def calcular_nombres_compuestos(registros, genero=None):
    conjunto = set()
    for registro in registros:
        if ' ' in registro.nombre and (genero is None or registro.genero == genero):
            conjunto.add(registro.nombre)
    return sorted(conjunto)

def calcular_frecuencia_media_nombre_años(registros, nombre, año_inicio, año_fin):
    suma_frecuencias = 0
    for registro in registros:
        if registro.nombre == nombre and (registro.año in range(año_inicio, año_fin)):
            suma_frecuencias += registro.frecuencia
    return (suma_frecuencias/len(range(año_inicio, año_fin)))

def calcular_nombre_mas_frecuente_año_genero(registros, año, genero):
    max_frecuencia = 0
    nombre_mas_frecuente = None
    for registro in registros:
        if registro.año==año and registro.genero==genero:
            if registro.frecuencia>max_frecuencia:
                max_frecuencia = registro.frecuencia
                nombre_mas_frecuente = registro.nombre
    return nombre_mas_frecuente
