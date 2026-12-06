# Problema 3 - Reabastecimiento de inventario
# Datos ficticios para fines académicos.

def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


inventario = [
    ["A001", "Taladro eléctrico", 5, 15],
    ["A002", "Puerta plegable", 10, 10],
    ["A003", "Martillo", 20, 12],
    ["A004", "Pintura blanca", 3, 18],
    ["A005", "Escalera", 7, 10]
]

print("INFORME DE REABASTECIMIENTO")
print("Artículo | Cantidad a pedir")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: {cantidad} unidades")
