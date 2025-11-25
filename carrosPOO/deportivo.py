from carros import  Carro #importamos
#creamos al hijo 1
class carro_deportivo(Carro):
    def __init__(self,modelo, color, tipo_combustible, numero_puertas):
        super().__init__(modelo, color, tipo_combustible)
        #colocamos los numevos ataributos creados
        self.puertas=numero_puertas
        #creamos los nuevos metodos para el carro deportivo

    def tipo_seguridad(self):
        return ("este vehiculo tiene una seguridad avanzada devido a la velocidad que alcanza")
    def luces(self):
        return ("las luces de este vehiculo son automaticas..")
    
    def imprimir_dato(self):
        info=f"modelo: {self.modelo}, color: {self.color}, combustible: {self.tipo_combustible}, puertas: {self.puertas}\n"
        info+=f"{self.tipo_seguridad}, {self.luces}"
        return info
    

    
    
