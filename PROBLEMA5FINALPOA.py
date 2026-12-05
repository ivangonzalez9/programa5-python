
# Problema 5 - Calculo de horas trabajadas

# Matriz de horas trabajadas:
# [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 9, 8, 8, 9, 8],
    ["Andres", 7, 7, 8, 7, 7],
    ["Laura", 8, 9, 8, 8, 9]
]


# Funcion para calcular y clasificar las horas
def calcular_jornada(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Mostrar resultados
print("REPORTE DE HORAS TRABAJADAS")
print("-" * 55)

for recurso in recursos:

    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("-" * 55)
