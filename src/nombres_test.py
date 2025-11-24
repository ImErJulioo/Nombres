from nombres import *

def test_leer_frecuencias_nombres(nombres):
    numero_registros = len(nombres)
    print(f"Leídos {numero_registros} registros")
    print("Mostrando los 3 primeros:")
    for registro in nombres[:3]:
        print(registro)
    print("Mostrando los 3 últimos:")
    for registro in (nombres)[-3:]:
        print(registro)

def test_filtrar_por_genero(registros, genero):
    numero_registros_genero = filtrar_por_genero(registros, genero)
    print(f"Número de registros con género '{genero}': {numero_registros_genero}")

def test_calcular_nombres(registros, genero=None):
    if genero=="Mujer":
        print(f"- {genero}es:", end=" ")
    elif genero=="Hombre":
        print(f"- {genero}s:", end=" ")
    else:
        print("Ambos géneros:", end=" ")
    print(calcular_nombres(registros, genero))

def test_calcular_top_nombres_de_año(registros, año, n, genero=None):
    if genero=="Mujer":
        print(f"- {genero}es:", end=" ")
    elif genero=="Hombre":
        print(f"- {genero}s:", end=" ")
    else:
        print("Ambos géneros:", end=" ")
    print(calcular_top_nombres_de_año(registros, año, n, genero))

def test_calcular_nombres_ambos_generos(registros):
    print("- Nombres:", end=" ")
    print(calcular_nombres_ambos_generos(registros))

def test_calcular_nombres_compuestos(registros, genero=None):
    if genero=="Mujer":
        print(f"- {genero}es:", end=" ")
    elif genero=="Hombre":
        print(f"- {genero}s:", end=" ")
    else:
        print("Ambos géneros:", end=" ")
    print(calcular_nombres_compuestos(registros, genero))

def test_calcular_frecuencia_media_nombre_años(registros, nombre, año_inicio, año_fin):
    print(f"La frecuencia medial del nombre {nombre} entre {año_inicio} y {año_fin} es ", end = " ")
    print(calcular_frecuencia_media_nombre_años(registros, nombre, año_inicio, año_fin))

def test_calcular_nombre_mas_frecuente_año_genero(registros, año, genero):
    nombre_mas_frecuente = calcular_nombre_mas_frecuente_año_genero(registros, año, genero)
    print(f"El nombre más frecuente en el año {año} para el género '{genero}' es: {nombre_mas_frecuente}")

if __name__ == "__main__":
    fichero = "data/frecuencias_nombres.csv"
    registros = leer_frecuencias_nombres(fichero)
    test_leer_frecuencias_nombres(registros)
    test_filtrar_por_genero(registros, "Hombre")
    test_calcular_nombres(registros, "Hombre")
    test_calcular_top_nombres_de_año(registros, 2008, 10)
    test_calcular_nombres_ambos_generos(registros)
    test_calcular_nombres_compuestos(registros, "Hombre")
    test_calcular_frecuencia_media_nombre_años(registros, "NEREA", 2005, 2010)