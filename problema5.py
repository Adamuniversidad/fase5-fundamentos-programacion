recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Ana", 9, 8.5, 9, 8, 8],
    ["Luis", 7, 8, 7.5, 8, 7],
    ["Marta", 10, 9, 8, 9, 8]
]

def evaluar_jornada(fila_recurso):
    nombre = fila_recurso[0]

    total_horas = 0
    for i in range(1, len(fila_recurso)):
        total_horas += fila_recurso[i]

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion

print("--- REPORTE SEMANAL DE HORAS TRABAJADAS ---")
for recurso in recursos:
    nombre, horas, estado = evaluar_jornada(recurso)
    print(f"Recurso: {nombre} | Total horas: {horas} | Clasificación: {estado}")
