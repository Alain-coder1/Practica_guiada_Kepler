prestamos = [
    {"titulo": "1984", "categoria": "Ficción", "dias": 15},
    {"titulo": "Sapiens", "categoria": "Ensayo", "dias": 22},
    {"titulo": "Watchmen", "categoria": "Cómic", "dias": 18},
    {"titulo": "El Quijote", "categoria": "Ficción", "dias": 30},
    {"titulo": "Breve historia", "categoria": "Ensayo", "dias": 25},
    {"titulo": "Batman", "categoria": "Cómic", "dias": 12}
]

# 1. Agrupar préstamos por categoría
categorias = {}

for libro in prestamos:
    cat = libro["categoria"]
    dias = libro["dias"]

    if cat not in categorias:
        categorias[cat] = []
    categorias[cat].append(dias)

# 2. Calcular promedio de días por categoría:
promedios = {}
for cat, lista_dias in categorias.items():
    promedios[cat] = sum(lista_dias) / len(lista_dias)

# 3. Identificar la categoría más prestada:
categoria_mas_prestada = max(categorias, key=lambda c: len(categorias[c]))

# 4. Mostrar libros con más de 20 días:
libros_mas_20 = [libro["titulo"] for libro in prestamos if libro["dias"] > 20]

# Resultado
print("Préstamos agrupados por categoría:")
print(categorias)

print("\nPromedio de días por categoría:")
print(promedios)

print("\nCategoría más prestada:")
print(categoria_mas_prestada)

print("\nLibros con más de 20 días de préstamo:")
print(libros_mas_20)