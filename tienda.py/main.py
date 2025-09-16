from producto import Producto
from precio import Precio


ven=Producto(1, "Chocolate", "123456", "10", "5", Precio("$2.500", "$2.000"))
print(ven.mostrarProducto())

ven=actualizarStock()
print(ven.mostrarProducto())