def limpiar_datos(ventas):
    # Elimina valores negativos o None
    ventas_limpias = []
    for v in ventas:
        if v != None and v > 0:
            ventas_limpias.append(v)
    return ventas_limpias


def calcular_estadisticas(ventas):
    # Calcula total, promedio, max y min
    total = sum(ventas)
    promedio = total / len(ventas)
    maximo = max(ventas)
    minimo = min(ventas)


    return {
        "total": total,
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }


def clasificar_ventas(ventas, umbral_bajo, umbral_alto):
    # Clasifica ventas en bajas, medias y altas
    bajas = []
    medias = []
    altas = []

    for v in ventas:
        if v < umbral_bajo:
            bajas.append(v)
        elif v < umbral_alto:
            medias.append(v)
        else:
            altas.append(v)

    return {
        "bajas": bajas,
        "medias": medias,
        "altas": altas
    }


def generar_reporte(ventas):
    ventas_limpias = limpiar_datos(ventas)

    cantidad_original = len(ventas)
    cantidad_limpia = len(ventas_limpias)
    eliminadas = cantidad_original - cantidad_limpia

    stats = calcular_estadisticas(ventas_limpias)
    clasificacion = clasificar_ventas(ventas_limpias, 2000, 4000)

    print("=== REPORTE DE VENTAS ===")
    print()
    print("Datos procesados:", cantidad_limpia, "ventas válidas (", eliminadas, "inválidas eliminadas )")
    print()
    print("Estadísticas:")
    print("  Total:", stats["total"])
    print("  Promedio:", round(stats["promedio"], 2))
    print("  Máximo:", stats["max"])
    print("  Mínimo:", stats["min"])
    print()
    print("Clasificación:")
    total_validas = len(ventas_limpias)
    print("  Ventas bajas (< 2000):", len(clasificacion["bajas"]), "(", round(len(clasificacion["bajas"])/total_validas*100, 1), "% )")
    print("  Ventas medias:", len(clasificacion["medias"]), "(", round(len(clasificacion["medias"])/total_validas*100, 1), "% )")
    print("  Ventas altas (>= 4000):", len(clasificacion["altas"]), "(", round(len(clasificacion["altas"])/total_validas*100, 1), "% )")


# Datos de prueba
ventas_brutas = [1500, -200, 2500, 0, 3000, 0, 4500, -100, 2800, 5000]

generar_reporte(ventas_brutas)