from base_datos import Base_dato
from deportivo import carro_deportivo
from publico import carro_publico
from carga_pesada import carro_carga
objeto_base_datos= Base_dato()
# Menu principal
def colocar_deportivo():
    modelo= input(("ingrese el modelo del vehiculo: "))
    color=input(("ingrese el color del carro deportivo: "))
    tipo_combustible=input(("ingrese el tipo del combustible que utiliza el vehiculo: "))
    numero_puertas=input(("ingrese el numero de puertas que tiene el vehiculo: "))
    objeto_deportivo= carro_deportivo(modelo, color, tipo_combustible, numero_puertas)
    objeto_mostrar=objeto_deportivo.imprimir_dato() 
    return objeto_mostrar

def colocar_pesada():
    modelo=input(("ingrese el modelo del vehiculo: "))
    color=input(("ingrese el color del vehiculo: "))
    tipo_combustible=input(("ingrese el tipo de combustible del vehiculo: "))
    tipo_motor=input(print("ingrese el tipo de motor del vehiculo: "))
    objeto_carga_pesada= carro_carga(modelo, color, tipo_combustible, tipo_motor)
    objeto_mostrar=objeto_carga_pesada.imprimir_dato()
    return objeto_mostrar

def colocar_publico():
    modelo=input(("ingrese el modelo del vehiculo: "))
    color=input(("ingrese el color del vehiculo: "))
    tipo_combustible=input(("ingrese el tipo de combustible de este vhiculo: "))
    cantidad_pasajeros=input(("ingrese la cantidad de pasaajeros que puede tener este vehiculo: "))
    num_puertas=input(("ingrese el numero de puertas que tiene el vehiculo: "))
    objeto_publico=carro_publico( modelo, color, tipo_combustible, cantidad_pasajeros, num_puertas)
    objeto_mostrar=objeto_publico.imprimir_dato()
    return objeto_mostrar

def agregar_carro():
    print("------AGRAGAR CARRO--------")
    print("1. deportivo")
    print("2. carga pesada")
    print("3. publico")
    tipo_carro= int(input("seleccione el tipo de carro que desea agregar: "))
    return tipo_carro

def seleccionar_opccion():
    while True:
        print("------MENU PRINCIPAL------")
        print("1. Agragar carro")
        print("2. Mostrar carros")
        print("3. Salir")
        opcion= int(input("selecciones una opccion del anterior menu: "))

        match opcion:
            case 1:
                tipo_carro=agregar_carro()
                match tipo_carro:
                    case 1: 
                        dato_deportivo= colocar_deportivo()
                        objeto_base_datos.agregar_carro(dato_deportivo)
                    case 2: 
                        dato_carga_pesada= colocar_pesada()
                        objeto_base_datos.agregar_carro(dato_carga_pesada)
                    case 3:
                        dato_publico=colocar_publico()
                        objeto_base_datos.agregar_carro (dato_publico)
            case 2:
                objeto_base_datos.imprimir_lista_carros()
            case 3:
                print("HAZ SALIDO DEL MENU")
                break


#=========================================== CODIGO PRINCIPAL =====================================================
seleccionar_opccion()


""""
objeto_base_datos= Base_dato()
objeto_deportivo= carro_deportivo("BMW", "amarillo", "gasolina extra", "das puertas") 
a=objeto_deportivo.tipo_seguridad()#hacemos instancia al metodo
b=objeto_deportivo.luces()
objeto_publico=carro_publico("buceta", "verde con blanco", "disel", "24 pasajeros", "una puerta")
c=objeto_publico.tipo_seguridad()
d=objeto_publico.sistema_ventanas()
objeto_carga_pesada= carro_carga("volqueta", "Blanca", "disel", "motor disel")
e=objeto_carga_pesada.arranque()
f=objeto_carga_pesada.tipo_seguridad()

objeto_base_datos.agregar_carro(objeto_deportivo)
objeto_base_datos.agregar_carro (objeto_publico)
objeto_base_datos.agregar_carro(objeto_carga_pesada)
objeto_base_datos.imprimir_lista_carros()
"""
