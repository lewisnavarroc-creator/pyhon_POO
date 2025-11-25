from botella import Botella
#creamos a los hijos
class Botellas_vidrio(Botella):
    def __init__(self,material, capacidad, diseño, almacenamiento, personalizacion): #los padres no pueden tener los nuevos atributos del hijo.
        super().__init__(material, capacidad, diseño)
        #creamos los atributos
        self.almacenamiento_bot=almacenamiento
        self.personalizacion_bot=personalizacion
        #creamos los metodos
    def imprimir_dato(self):
        info=f"material: {self.material}, capacidad: {self.capacidad}, diseño: {self.diseño}, almacenamiento: {self.almacenamiento_bot},personalizacion: {self.personalizacion_bot}"
        return info
    def manejo(self):
        return print ("esta botella tiene unos cuidado mayores")

