#creamos al padre
class Animales():
    #creamos el metodo construcctor 
    def __init__(self,nombre,edad,habitat,tamaño,color):
        self.nombre=nombre
        self.edad=edad
        self.habitat=habitat
        self.tamaño=tamaño
        self.color=color 
    #creamos metodos
    def moverse(self):
        return print("la movilidad de cada animal varia segun su especie")
    def dormir(self):
        return print("el descanso de cada animal varia segun su especie")
    def imprimir_dato(self):
        info=f"nomnbre: {self.nombre}, edad: {self.edad}, habitat: {self.habitat}, tamaño: {self.tamaño}, color: {self.color}"
        return info 
    
        
