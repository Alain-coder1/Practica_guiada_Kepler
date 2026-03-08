# Datos de ventas mensuales
enero = 4500
febrero = 5200
marzo = 4800
abril = 5100
mayo = 5300
junio = 4700
julio = 4900
agosto = 5200
septiembre = 5000
octubre = 5500
noviembre = 5600
diciembre = 5800

# Cálculo del total y promidio
total = (enero + febrero + marzo + abril + mayo + junio +
         julio + agosto + septiembre + octubre + noviembre + diciembre)

promedio = total / 12

# Identificar el mes con mayores ventas
mayor_venta = max(enero, febrero, marzo, abril, mayo, junio,
                  julio, agosto, septiembre, octubre, noviembre, diciembre)

# Determinar si se alcanzó la meta anual
meta = 50000
se_alcanzo_meta = total >= meta

# Resultado
print("Total anual:", total)
print("Promedio mensual:", promedio)
print("Mayor venta del año:", mayor_venta)
print("¿Se alcanzó la meta anual?", se_alcanzo_meta)