#cramos al padre
class Botella():
    #creamos metodo contructor
    def __init__(self,material, capacidad, diseño):
        self.material=material
        self.capacidad=capacidad
        self.diseño=diseño
        #creamos los metodos
    def contener_liquidos(self):
        return print(f"la capacidad de liquido de la botella es variado {self.capacidad}")
    def edad_manejo(self):
        return print("la edad minima para manipular el material es 15 años")
    def tipo_sellado(self):
        return print("el tipo de cellado de la bebida es variado")
    

    