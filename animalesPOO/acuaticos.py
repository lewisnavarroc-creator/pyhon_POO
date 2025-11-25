from animales import Animales
#creamos al hijo 
class Acuaticos(Animales):
    def __init__(self,nombre, edad, habitat, tamaño, color, desplazamiento): #colocamos los nuevos atributos 
        super().__init__(nombre, edad, habitat, tamaño, color)
        #creamos los nuevos atributos para el hijo
        self.desplazamiento=desplazamiento
        #creamos los metodos
    def imprimir_dato(self):
        info=f"nombre: {self.nombre}, edad: {self.edad}, habitat: {self.habitat}, tamaño: {self.tamaño}, color: {self.color}, desplazamiento: {self.desplazamiento}, "
        return info
    def reproduccion(self):
        return print("estos animales tienen una repoduccion de que La mayoría son ovíparos, es decir, ponen huevos.")