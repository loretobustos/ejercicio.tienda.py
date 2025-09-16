class Producto():
    def __init__(self, id, nombreProducto, codigoProveedor, stockInicial, stockCritico, precio):
        self.id=id
        self.nombreProducto=nombreProducto
        self.codigoProveedor=codigoProveedor
        self.stockInicial=stockInicial
        self.stockCritico=stockCritico
        self.precio=precio

    def mostrarProducto(self):
        return  "\nDatos del Producto\n"+\
                "Id                          : "+str(self.id)+"\n"+\
                "Nombre del Producto         : "+str(self.nombreProducto)+"\n"+\
                "Codigo del Proveedor        : "+str(self.codigoProveedor)+"\n"+\
                "Stock Inicial               : "+str(self.stockInicial)+"\n"+\
                "Stock Critico               : "+str(self.stockCritico)+"\n"+\
                self.precio.mostrarPrecio()
    #el mstrarPrecio que aparece en el self, sirve para enlazar producto con precio y poder 
    #mostrarlo en el main


    def actualizarStock(self):
        self.id=int(input("ID: "))
        self.nombreProducto=input("Nombre del Producto: ")
        self.codigoProveedor=input("Codigo del Proveedor: ")
        self.stockInicial=input("Stock Inicial: ")
        self.stockCritico=input("Stock Critico: ")
        self.precio.precioVenta=input("Precio Venta: ")
        self.precio.precioLista=input("Precio Lista: ")

    #def cambiarCategoria(self):
    #def mostrarStcokCritico(self):
