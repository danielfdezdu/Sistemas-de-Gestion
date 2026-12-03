# BOLETIN PYTHON

# ------------------------------------------------------------------ #

# Ej 1

nombre = "Teclado mecánico"
referencia = "TEC001"
precio = 59.90
disponible = 'true'

print(nombre, "\n", referencia, "\n", precio, "\n", disponible)

# ------------------------------------------------------------------ #

# Ej 2

nombre_cliente = None
apellidos_cliente = None
nif_cliente = None
correo_cliente = None
telefono_cliente = None

# ------------------------------------------------------------------ #

# Ej 3

precio_inicial = 100
incremento = 0.10
nuevo_precio = precio_inicial + precio_inicial * incremento

print(precio_inicial, "\n", nuevo_precio)

# ------------------------------------------------------------------ #

# Ej 4

nombre_producto = "nombre"
precio_producto = 20
cantidad_producto = 5
producto_activo = True

print(type(nombre_producto), nombre_producto, "\n",
      type(precio_producto), precio_producto, "\n",
      type(cantidad_producto), cantidad_producto, "\n",
      type(producto_activo), producto_activo, "\n")

# ------------------------------------------------------------------ #

# Ej 5

nombre = input("Introduzca el nombre: ")
referencia = input("Introduzca la referencia: ")
precio = int(input("Introduzca el precio: "))

print(nombre, "\n", referencia, "\n", precio)

# ------------------------------------------------------------------ #

# Ej 6

nombre_producto = input("Introduzca el nombre del producto: ")
precio_unitario = int(input("Introduzca el precio unitario: "))
cantidad_solicitada = int(input("Introduzca la cantidad solicitada: "))

importe_total = precio_unitario * cantidad_solicitada

print("Producto: ", nombre_producto, "\n",
      "Precio: ", precio_unitario, "\n",
      "Cantidad: ", cantidad_solicitada, "\n",
      "Importe total", importe_total, "\n")

# ------------------------------------------------------------------ #

# Ej 7

nombre_cliente = input("Introduzca el nombre: ")
nif_cliente = input("Introduzca el NIF: ")
correo_cliente = input("Introduzca el correo: ")
telefono_cliente = input("Introduzca el telefono: ")

if nombre_cliente is not None and nif_cliente is not None and correo_cliente is not None and telefono_cliente is not None:
    print("El cliente se ha registrado correctamente: ",
          nombre_cliente, "\n",
          nif_cliente, "\n",
          correo_cliente, "\n",
          telefono_cliente, "\n")

# ------------------------------------------------------------------ #

# Ej 8

euros = int(input("Introduzca una cantidad: "))
tipo_cambio = float(input("Introduzca el tipo de cambio: "))

importe_equivalente = euros * tipo_cambio

print(euros, "euros con un tipo de cambio de", tipo_cambio,
      "equivalen a ", importe_equivalente, "dolares.")

# ------------------------------------------------------------------ #

# Ej 9

precio = int(input("Introduzca el precio sin impuestos: "))
iva = 0.21

precio_final = precio + precio * iva

print(precio, "\n",
      iva, "\n",
      precio_final, "\n")

# ------------------------------------------------------------------ #

# Ej 10

importe = int(input("Introduzca el importe: "))
descuento = 0.10

if importe > 500:
    importe_final = importe - importe * descuento
    print(importe_final)

# ------------------------------------------------------------------ #

# Ej 11

stock_actual = 10
cantidad_solicitada = int(input("Introduzca una cantidad: "))

if stock_actual >= cantidad_solicitada:
    print("Hay suficientes existencias")
else:
    print("No hay suficientes existencias")

# ------------------------------------------------------------------ #

# Ej 12

esta_activo = True
tiene_credito = True
importe_pedido = 0

if esta_activo and tiene_credito and importe_pedido > 0:
    print("El pedido puede tramitarse")
else:
    print("El pedido no puede tramitarse")

# ------------------------------------------------------------------ #

# Ej 13

precio_producto = float(input("Introduzca precio: "))

if precio_producto < 20:
    print("Producto economico")
elif 20 <= precio_producto <= 100:
    print("Producto estandar")
elif precio_producto > 100:
    print("Producto premium")

# ------------------------------------------------------------------ #

# Ej 14

stock = int(input("Introduzca el stock: "))

if stock == 0:
    print("Sin existencias")
elif 1 <= stock <= 5:
    print("Stock bajo")
elif 6 <= stock <= 20:
    print("Stock normal")
elif stock > 20:
    print("Stock suficiente")

# ------------------------------------------------------------------ #

# Ej 15

importe_acumulado = float(input("Introduzca el importe acumulado: "))

if importe_acumulado < 1000:
    print("Bronce")
elif 1000 <= importe_acumulado <= 5000:
    print("Plata")
elif importe_acumulado > 5000:
    print("Oro")

# ------------------------------------------------------------------ #

# Ej 16

importe_pedido = int(input("Introduzca el importe del pedido: "))
estado_cliente = int(input("Introduzca el estado del cliente ( True (0) / False (1) ): "))
estado = True

if estado_cliente == 0:
    estado = True
elif estado_cliente == 1:
    estado = False

if importe_pedido > 0 and estado:
    print("El pedido ha sido confirmado")
elif importe_pedido > 0 and not estado:
    print("El pedido no ha sido confirmado porque el cliente no está activo")
elif importe_pedido <= 0 and estado:
    print("El pedido no ha sido confirmado porque el importe del pedido es menor o igual que cero")
else:
    print("El pedido no ha sido confirmado porque el importe del pedido es menor que cero y el cliente no está activo")

# ------------------------------------------------------------------ #

# Ej 17

lista = ["p1", "p2", "p3", "p4", "p5"]

for producto in lista:
    print(producto)

# ------------------------------------------------------------------ #

# Ej 18

numero_productos = int(input("Inserte el número de productos: "))
suma_productos = 0
precio_medio = 0
contador = 0

while contador < numero_productos:
    precio_producto = float(input("Inserte el precio del producto: "))
    contador = contador + 1
    suma_productos += precio_producto

precio_medio = suma_productos / numero_productos

print("Número de productos: ", numero_productos)
print("Precio total : ", suma_productos)
print("Precio medio de los productos: ", precio_medio)
