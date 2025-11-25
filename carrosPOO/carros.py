#creamos al padre
class Carro():
    #creamos el metodo constructor
    def __init__(self, modelo, color, tipo_conbustible):
        self.modelo=modelo
        self.color=color
        self.tipo_combustible=tipo_conbustible
    #creamos los metodos
    def arranque(self):
        if self.modelo== "BMW":
           print("tiene un arranque que alcanza los 100 km/h en tan solo 3.5 segundos")
        else:
            print("el arranque de este vehiculo es de embrague")
    def apagado(self):
        return print("apagando motor....")
    def aceleracion_frenado(self):
        return print("el motor se encuantra en funcionamiento y tiene un frenado automatico.")