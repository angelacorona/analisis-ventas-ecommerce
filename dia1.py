import csv
from collections import defaultdict
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt


with open("ventas.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("Columnas del dataset:")
    print(header)

    print("\nPrimeras filas de datos:")
    for i, row in enumerate(reader):
        if i < 5:
            print(row)
count = 0

with open("ventas.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)  # saltar encabezado
    for row in reader:
        count += 1

print("\nNúmero total de filas:", count)
from collections import Counter

tallas = []

with open("ventas.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)

    # busca el índice de la columna talla
    talla_index = header.index("talla")  # ⚠️ cambia "talla" si tu columna se llama diferente

    for row in reader:
        tallas.append(row[talla_index])

conteo_tallas = Counter(tallas)

print("\nVentas por talla:")
for talla, cantidad in conteo_tallas.items():
    print(talla, ":", cantidad)
from collections import defaultdict

ventas_por_talla = defaultdict(float)

with open("ventas.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)

    talla_index = header.index("talla")      # cambia si tu columna se llama distinto
    price_index = header.index("price")    # cambia si es otro nombre
    unidades_vendidas_index = header.index("unidades_vendidas")  # cambia si es otro nombre

    for row in reader:
        talla = row[talla_index]
        price = float(row[price_index])
        unidades_vendidas = int(row[unidades_vendidas_index])

        ventas_por_talla[talla] += price * cantidad

print("\nVentas totales por talla:")
for talla, total in ventas_por_talla.items():
    print(talla, ":", round(total, 2))
import matplotlib.pyplot as plt

tallas = list(ventas_por_talla.keys())
ventas = list(ventas_por_talla.values())

plt.figure()
plt.bar(tallas, ventas)
plt.title("Ventas totales por talla")
plt.xlabel("Talla")
plt.ylabel("Ingresos")
plt.show()
