from botella_plastico import Botellas_plasticas
from botella_vidrio import Botellas_vidrio
from base_datos import Base_datos
objeto_base_datos=Base_datos()

#menu principal
def colocar_botella_vidrio():
    material=input("ingrese el material de la botella: ")
    capacidad=input("ingrese la capacidad de la botella: ")
    diseño=input("ingrese el diseño de la botella: ")
    almacenamiento=input("ingrese el almacenamiento que tiene esta botella: ")
    personalizacion=input("ingrese la personalizacion que le deseas hacer a la botella: ")
    objeto_botella_vidrio= Botellas_vidrio(material, capacidad, diseño, almacenamiento, personalizacion)
    objeto_mostrar=objeto_botella_vidrio.imprimir_dato()
    return objeto_mostrar

def colocar_botella_plastica():
    material=input("ingrese el material de la botella: ")
    capacidad=input("ingrese la capacidad de la botella: ")
    diseño=input("ingrese el diseño de la botella: ")
    almacenamiento=input("ingrese el allmacenamiento de la botella: ")
    personalizacion=input("ingrese la personalizacion que le deseas hacer a la botella: ")
    objeto_botellas_plastica= Botellas_vidrio(material, capacidad, diseño, almacenamiento, personalizacion)
    objeto_mostrar=objeto_botellas_plastica.imprimir_dato()
    return objeto_mostrar

def agregar_botella():
    print("------- AGREGAR BOTELLA-------")
    print("1. Botella plastica")
    print("2. Botella vidrio")
    tipo_botella=int(input("ingrese el tipo de botella: "))
    return tipo_botella

def seleccionar_opccion():
    while True:
        print("-----MENU PRINCIPAL-----")
        print("1. agreagr botella")
        print("2. mostrar botella")
        print("3.  salir")
        opcion=int(input("seleccione una opcion del menu: "))

        match opcion:
            case 1: 
                tipo_botella=agregar_botella()
                match tipo_botella:
                    case 1: 
                        dato_botella_plastica= colocar_botella_plastica()
                        objeto_base_datos.agregar_botella(dato_botella_plastica)
                    case 2:
                        dato_botella_vidrio=colocar_botella_vidrio()
                        objeto_base_datos.agregar_botella(dato_botella_vidrio)
            case 2:
                objeto_base_datos.imprimir_lista_botellas()
            case 3:
                print("HAZ SALIDO DEL MENU")
                break
                
                        

#============================================= PRINCIPAL ================================================
seleccionar_opccion()
"""
objeto_botellas_plastica= Botellas_plasticas("plastico","100 Ml", "lisa", "1L", "roja con blanco")
#hacemos instancia del metodo 
a= objeto_botellas_plastica.reutilizacion()
objeto_botella_vidrio= Botellas_vidrio("vidrio", "200 ml", "lisa", "200L", "transparente")
B= objeto_botella_vidrio.manejo()
objeto_base_datos= Base_datos()

objeto_base_datos.agregar_botella(objeto_botellas_plastica)
objeto_base_datos.agregar_botella(objeto_botella_vidrio)
objeto_base_datos.imprimir_lista_botellas()
"""