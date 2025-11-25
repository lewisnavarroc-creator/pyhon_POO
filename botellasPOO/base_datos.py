class Base_datos:
    def __init__(self):
        self.lista_botella=[]

    def agregar_botella(self,nueva_botella):
        self.lista_botella.append(nueva_botella)
    
    def imprimir_lista_botellas(self):
        for botella in self.lista_botella:
            print(botella)          