class Base_dato:
    def __init__(self):
        self.lista_carros=[]

    def agregar_carro(self,nuevo_carro):
        self.lista_carros.append(nuevo_carro)

    def imprimir_lista_carros(self):
        for carros in self.lista_carros:
            print(carros)
    
