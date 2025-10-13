class Producto:
    def __init__(self, nombre, precio,cantidad,fecha_vencimiento):      

        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.fecha_vencimiento = fecha_vencimiento
        self.__ganancia = 0.3
    def __prueba(self):
        self.__ganancia
        print(self.__ganancia)   

pitahaya=Producto("pitahaya",5000,20,"2024-12-30")
print(pitahaya.nombre)