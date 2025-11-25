from botella import Botella
class Botellas_plasticas(Botella):
    def __init__(self, material,capacidad, diseño, almacenamiento, personalizacion): #colocamos los nuevos atributos
        super ().__init__(material,capacidad, diseño )
        #creamos los nuevos atributos para el hijo
        self.capacidad_bot=almacenamiento
        self.modelo_bot=personalizacion
        #creamos los metodos
    def imprimir_dato(self):
        info=f"material: {self.material}, capacidad: {self.capacidad}, diseño: {self.diseño}, almacenamiento: {self.capacidad_bot}, personalizacion: {self.modelo_bot} "
        return info
    def reutilizacion(self):
        return print("esta botella es reutilizable muchas veces")

