def clasificar_prestamo(dias):
    if dias <= 21:
        return {
            "estado": "A tiempo",
            "penalizacion": 0
        }
    elif 22 <= dias <= 30:
        penalizacion = (dias - 21) * 0.50
        return {
            "estado": "Retraso leve",
            "penalizacion": penalizacion
        }
    else:
        penalizacion = (dias - 30) * 1.00
        return {
            "estado": "Retraso grave",
            "penalizacion": penalizacion
        }

# Datos de prueba
prestamos_dias = [15, 22, 18, 35, 25, 12, 40, 19, 28, 33]

# Inicializar estadísticas
estadisticas = {
    "A tiempo": 0,
    "Retraso leve": 0,
    "Retraso grave": 0
}

penalizacion_total = 0

# Procesar y mostrar estadísticas
for dias in prestamos_dias:
    resultado = clasificar_prestamo(dias)
    estado = resultado["estado"]
    penalizacion = resultado["penalizacion"]

    estadisticas[estado] += 1
    penalizacion_total += penalizacion

# Resultado
print("Estadísticas de préstamos:")
print(estadisticas)
print("Penalización total:", penalizacion_total, "€")