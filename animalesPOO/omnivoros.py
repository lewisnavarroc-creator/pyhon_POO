from animales import Animales
#creamos al hijo 
class Omnivoros(Animales):
    def __init__(self,nombre, edad, habitat, tamaño, color, movilidad): #colocamos los nuevos atributos 
        super().__init__(nombre, edad, habitat, tamaño, color)
        #creamos los nuevos atributos para el hijo
        self.movilidad=movilidad
        #creamos los metodos
    def imprimir_dato(self):
        info=f"nombre: {self.nombre}, edad: {self.edad}, habitat: {self.habitat}, tamaño: {self.tamaño}, color: {self.color}, movilidad: {self.movilidad}, "
        return info
    def moverse(self):
        return print("tienen una movilidad terreste acuatica y aerea...")