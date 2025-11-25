from animales import Animales
#creamos al hijo 
class Insectos(Animales):
    def __init__(self,nombre, edad, habitat, tamaño, color,desplazamientos): #colocamos los nuevos atributos 
        super().__init__(nombre, edad, habitat, tamaño, color)
        #creamos los nuevos atributos para el hijo
        self.desplazamiento=desplazamientos
        #creamos los metodos
    def imprimir_dato(self):
        info=f"nombre: {self.nombre}, edad: {self.edad}, habitat: {self.habitat}, tamaño: {self.tamaño}, color: {self.color}, desplazamiento: {self.desplazamiento}"
        return info
    def alimentacion(self):
        return print("su alimentacion varia segun su edad pero mas que todo su alimentacion es de nectar y savia.")