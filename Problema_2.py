# Nombre: Angie Katherin Rincon Ruiz
# Grupo: 213022_341
# Programa: Ingenieria de Sistemas
# Código fuente: autoría propia

# Problema 2: Gestión de precios de un menú de restaurante

#Solicitar al usuario los datos para alimentar el menú

umbral_precio = float(input("Ingrese el umbral de precio para el menú: "))

print("Categorías  disponibles")
print("1. Entradas")
print("2. Platos principales")
print("3. Bebidas")

categoria_promocion = int(input("Seleccione la categoría a la que se aplicará la promoción (1-3): "))

cantidad_platos = int(input("Ingrese la cantidad de platos que tiene el menú: "))

# Matriz

menu = []
for i in range(cantidad_platos):
    print(f"Información del plato No.{i + 1}: ")
    nombre = input("Nombre: ")
    categoria = int(input("Categoría (1-3): "))
    precio = float(input("Precio: "))
    menu.append([nombre, categoria, precio])

# Función para la promoción

def calcular_precio_final(categoria,precio):
    if categoria == categoria_promocion and precio > umbral_precio:
        return precio * 0.85  # Aplicar un descuento del 15%
    return precio

# Mostrar resultados

print("\n" + "=" * 72)
print("MENÚ DE RESTAURANTE")
print("=" * 72)

print("+----+----------------------+-----------+------------------+-------------------+")
print("| No | Nombre               | Categoría | Precio base      | Precio Final      |")
print("+----+----------------------+-----------+------------------+-------------------+")

for i, producto in enumerate(menu, start=1):

    nombre= producto[0]
    categoria= producto[1]
    precio= producto[2]
    
    precio_final = calcular_precio_final(categoria, precio)

    print(f"| {i:<2} | {nombre:<20} | {categoria:9} | ${precio:>14.2f}  | ${precio_final:>15.2f}  |")
    print("+----+----------------------+-----------+------------------+-------------------+")
    print (f"Se ha aplicado un 15% a los productos de la categoría: {categoria_promocion} con precio mayor a: {umbral_precio}   ")
    


