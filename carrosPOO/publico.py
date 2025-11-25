from carros import Carro #importamos
#creamos al hijo 2
class carro_publico(Carro):
    def __init__ (self, modelo, color, tipo_conbustible, cantidad_pasajero, num_puertas): # colocamos los atributos del padre y le creamos al hijo si es necesario.
        super().__init__(modelo, color, tipo_conbustible)#utilizamos el super para que el hijo llame al padre
        #colocamos los nuevos atributos que le creamos al hijo 
        self.pasajeros=cantidad_pasajero
        self.puertas=num_puertas
        #creamos los nuevos metodos para el carro publico
    
    def tipo_seguridad(self):
        return print("este vehiculo cuenta con camaras de seguridad  y elementos físicos como cinturones o salidas de emergencia.")
    def sistema_ventanas(self):
        return print("tiene ventanas corredizas, fijas, abatibles o combinadas, diseñadas para ventilación, seguridad y resistencia a vibraciones.")
    
    def imprimir_dato(self):
        info=f"modelo: {self.modelo}, color: {self.color}, combustible: {self.tipo_combustible}, pasajeros: {self.pasajeros}, puertas: {self.puertas}"
        info+=f"{self.tipo_seguridad}, {self.sistema_ventanas}"
        return info