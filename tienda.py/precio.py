class Precio():
    def __init__(self, precioVenta, precioLista):
        self.precioVenta=precioVenta
        self.precioLista=precioLista

    def mostrarPrecio(self):
        #registroVenta=self.precioVenta+self.precioLista
        return  "Detalle de la Venta\n"+\
                "Precio Venta          :"+str(self.precioVenta)+"\n"+\
                "Precio Lista          :"+self.precioLista
                #"Resumen de la Venta   :"+str(registroVenta)