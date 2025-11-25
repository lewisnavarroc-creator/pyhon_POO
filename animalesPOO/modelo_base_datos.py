
class Base_datos:
    def __init__(self):
        self.lista_animales=[]

    def agregar_animal(self,nuevo_animal):
        self.lista_animales.append(nuevo_animal)

    def imprimir_lista_animal(self):
        for animal in self.lista_animales: 
                print(animal)
        