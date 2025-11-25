from carros import Carro #importamos
#creamos al hijo 3
class carro_carga(Carro):
    def __init__ (self,modelo, color, tipo_conbustible, tipo_motor): #colocamos los atributos del padre y le creamos nuevos al hijo si es necesario 
        super(). __init__(modelo, color, tipo_conbustible)#utilizamos el super para que el hijo llame al padre
        #colocamos los nuevos atributos que le creamos al hijo  
        self.motor=tipo_motor
        #creamos los nuevos metodos para el carro de carga pesada
    
    def arranque(self):
        return print("utilizan principalmente un sistema de arranque eléctrico mediante motor de arranque")
    def tipo_seguridad(self):
        return print("frenos ABS, cinturón, cabina reforzada y monitoreo GPS.")
    
    def imprimir_dato(self):
        info=f"modelo: {self.modelo}, color: {self.color}, combustible: {self.tipo_combustible}, motor: {self.motor}"
        info+=f"{self.arranque}, {self.tipo_seguridad}"
        return info