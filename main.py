
# Importamos las clases de los otros archivos.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos el restaurante.
restaurante = Restaurante("Sabor Casero")


# Creamos los productos.
producto1 = Producto("Seco de pollo", 3.50, "Plato principal")
producto2 = Producto("Jugo natural", 1.25, "Bebida")
producto3 = Producto("Ensalada de frutas", 2.00, "Postre")


# Creamos los clientes.
cliente1 = Cliente("Maria Lopez", "1723456789")
cliente2 = Cliente("Carlos Perez", "1712345678")


# Agregamos los productos.
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)


# Agregamos los clientes.
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)


# Mostramos la información.
print("BIENVENIDO AL RESTAURANTE")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
restaurante.mostrar_resumen()
