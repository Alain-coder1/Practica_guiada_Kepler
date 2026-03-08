import random

def generar_datos(n=100):
    categorias = ["Ficción", "Ensayo", "Cómic", "Poesía"]
    datos = []

    for i in range(n):
        prestamo = {
            "categoria": random.choice(categorias),
            "dias": random.randint(5, 45)
        }
        datos.append(prestamo)

    return datos


def analizar_por_categoria(prestamos):
    categorias = {}

    # Agrupar
    for p in prestamos:
        cat = p["categoria"]
        dias = p["dias"]

        if cat not in categorias:
            categorias[cat] = []
        categorias[cat].append(dias)

    # Calcular estadísticas
    resultados = {}
    total_prestamos = len(prestamos)

    for cat, lista_dias in categorias.items():
        promedio = sum(lista_dias) / len(lista_dias)
        porcentaje = (len(lista_dias) / total_prestamos) * 100

        resultados[cat] = {
            "cantidad": len(lista_dias),
            "promedio": promedio,
            "porcentaje": porcentaje
        }

    return resultados


def analizar_por_estado(prestamos):
    estados = {
        "A tiempo": 0,
        "Retraso leve": 0,
        "Retraso grave": 0
    }

    for p in prestamos:
        dias = p["dias"]

        if dias <= 21:
            estados["A tiempo"] += 1
        elif dias <= 30:
            estados["Retraso leve"] += 1
        else:
            estados["Retraso grave"] += 1

    return estados


def calcular_penalizaciones(prestamos):
    total_penal = 0
    cantidad_con_penal = 0

    for p in prestamos:
        dias = p["dias"]

        if dias > 21 and dias <= 30:
            penal = (dias - 21) * 0.50
            total_penal += penal
            cantidad_con_penal += 1

        elif dias > 30:
            penal = (dias - 30) * 1.00
            total_penal += penal
            cantidad_con_penal += 1

    if cantidad_con_penal > 0:
        promedio = total_penal / cantidad_con_penal
    else:
        promedio = 0

    return total_penal, promedio


def main():
    datos = generar_datos(100)

    print("=== ANÁLISIS DE BIBLIOTECA ===\n")

    # --- Categorías ---
    cat_info = analizar_por_categoria(datos)
    print(">> Análisis por categoría:")
    for cat, info in cat_info.items():
        print(f"  {cat}: {info['cantidad']} préstamos, promedio {info['promedio']:.2f} días, {info['porcentaje']:.1f}% del total")
    print()

    # --- Estados ---
    estados = analizar_por_estado(datos)
    print(">> Análisis por estado:")
    for estado, cantidad in estados.items():
        print(f"  {estado}: {cantidad}")
    print()

    # --- Penalizaciones ---
    total_penal, prom_penal = calcular_penalizaciones(datos)
    print(">> Penalizaciones:")
    print("  Total recaudado:", round(total_penal, 2), "€")
    print("  Promedio por préstamo con penalización:", round(prom_penal, 2), "€")
    print()

    # --- Top 5 ---
    print(">> Top 5 préstamos más largos:")
    ordenados = sorted(datos, key=lambda x: x["dias"], reverse=True)
    top5 = ordenados[:5]

    for p in top5:
        print(f"  {p['categoria']} - {p['dias']} días")


if __name__ == "__main__":
    main()