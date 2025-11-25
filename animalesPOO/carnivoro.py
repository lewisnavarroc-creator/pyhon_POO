from animales import Animales
#creamos al hijo 
class Carnivoros(Animales):
    def __init__(self,nombre, edad, habitat, tamaño, color, alimentacion, movilidad): #colocamos los nuevos atributos 
        super().__init__(nombre, edad, habitat, tamaño, color)
        #creamos los nuevos atributos para el hijo
        self.alimentacion=alimentacion
        self.movilidad=movilidad
        #creamos los metodos
    def imprimir_dato(self):
        info=f"nombre: {self.nombre}, edad: {self.edad}, habitat: {self.habitat}, tamaño: {self.tamaño}, color: {self.color}, movilidad: {self.movilidad}, alimentacion: {self.alimentacion}"
        return info
    def instintos(self):
        return print("posee instintos altamente desarrollados de caza, defensa, supervivencia y cuidado parental, todos esenciales para su vida en ambientes acuáticos y terrestres.")