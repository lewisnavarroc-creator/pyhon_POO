from modelo_base_datos import Base_datos #importamos la base de datos
from acuaticos import Acuaticos  
from carnivoro import Carnivoros
from insectos import Insectos
from mamiferos_hervbivoros import Hervivioros
from omnivoros import Omnivoros
from animales import Animales
objeto_base_datos= Base_datos()

def color_acuaticos():
    nombre=input("ingrese el monbre del animal: ")
    edad=input("ingrese la edad del animal: ")
    habitat=input("ingrese el habitat del animal: ")
    tamaño=input("ingrese el tamaño del animal: ")
    color=input("ingrese el color del animal: ")
    desplazamiento=input("ingrese el dezplazamiento del animal: ")
    objeto_acuaticos=Acuaticos(nombre, edad, habitat, tamaño, color, desplazamiento)
    objeto_mostrar=objeto_acuaticos.imprimir_dato()
    return objeto_mostrar

def colocar_carnivoros():
    nombre=input("ingrese el monbre del animal: ")
    edad=input("ingrese la edad del animal: ")
    habitat=input("ingrese el habitat del animal: ")
    tamaño=input("ingrese el tamaño del animal: ")
    color=input("ingrese el color del animal: ")
    alimentacion=input("ingrese la alimentacion del animal: ")
    movilidad=input("ingrese la movilidad del animal: ")
    objeto_carnivoro=Acuaticos(nombre, edad, habitat, tamaño, color, alimentacion, movilidad)
    objeto_mostrar=objeto_carnivoro.imprimir_dato()
    return objeto_mostrar


def colocar_mamiferos_herbivoros():
    nombre=input("ingrese el monbre del animal: ")
    edad=input("ingrese la edad del animal: ")
    habitat=input("ingrese el habitat del animal: ")
    tamaño=input("ingrese el tamaño del animal: ")
    color=input("ingrese el color del animal: ")
    movilidad=input("ingrese la movilidad del animal: ")
    objeto_mamifero= Hervivioros(nombre,edad,habitat,tamaño,color, movilidad)
    objeto_mostrar=objeto_mamifero.imprimir_dato()
    return objeto_mostrar


def colocar_insectos():
    nombre=input("ingrese el monbre del animal: ")
    edad=input("ingrese la edad del animal: ")
    habitat=input("ingrese el habitat del animal: ")
    tamaño=input("ingrese el tamaño del animal: ")
    color=input("ingrese el color del animal: ")
    desplazamiento=input("ingrese el dezplazamiento del animal: ")
    objeto_insectos= Insectos(nombre, edad, habitat, tamaño, color,desplazamiento)
    objeto_mostrar=objeto_insectos.imprimir_dato()
    return objeto_mostrar

def colocar_omnivoros():
    nombre=input("ingrese el monbre del animal: ")
    edad=input("ingrese la edad del animal: ")
    habitat=input("ingrese el habitat del animal: ")
    tamaño=input("ingrese el tamaño del animal: ")
    color=input("ingrese el color del animal: ")
    movilidad=input("ingrese la movilidad del animal: ")
    objeto_omnivoros= Omnivoros(nombre, edad, habitat, tamaño, color, movilidad)
    objeto_mostrar=objeto_omnivoros.imprimir_dato()
    return objeto_mostrar

def agregar_animal():
    print("------- AGREGAR ANIMAL-------")
    print("1. animal acuatico")
    print("2. animal carnivoro")
    print("3. animal omnivoro")
    print("4. animal insectos")
    print("5. animal hervivoro")
    tipo_botella=int(input("ingrese el tipo de animal: "))
    return tipo_botella

def seleccionar_opccion():
    while True:
        print("-----MENU PRINCIPAL-----")
        print("1. agreagr animal")
        print("2. mostrar animal")
        print("3.  salir")
        opcion=int(input("seleccione una opcion del menu: "))

        match opcion:
            case 1: 
                tipo_animal=agregar_animal()
                match tipo_animal:
                    case 1: 
                        dato_acuaticos=color_acuaticos()
                        objeto_base_datos.agregar_animal(dato_acuaticos)
                    case 2: 
                        dato_carnivoro=colocar_carnivoros()
                        objeto_base_datos.agregar_animal(dato_carnivoro) 
                    case 3: 
                        dato_hervivoro=colocar_mamiferos_herbivoros()
                        objeto_base_datos.agregar_animal(dato_hervivoro)
                    case 4:
                        dato_omnivoros=colocar_omnivoros()
                        objeto_base_datos.agregar_animal(dato_omnivoros) 
                    case 5:
                        dato_mamifero=colocar_mamiferos_herbivoros()
                        objeto_base_datos.agregar_animal(dato_mamifero)
            case 2:
                objeto_base_datos.imprimir_lista_animal()
            case 3:
                print("HAZ SALIDO DEL MENU")
                break
                        
#--------------------------------------------------------------------------------CODIGO PRINCIPAL -----------------------------------------------------------------------------

seleccionar_opccion()
"""
objeto_base_datos=Base_datos() #hemos creado la instancia del objeto
objeto_animales= Animales("animales", "varia su edad","varia su habitat","varia su tamaño","varia su color")
h=objeto_animales.moverse()
u=objeto_animales.dormir()
objeto_acuaticos=Acuaticos("pez", "3 años", "mar", "15 cm", "azul,amarillo,gris", "su desplazamiento es nadando")
a= objeto_acuaticos.reproduccion()
objeto_carnivoro= Carnivoros("cocodrilo", "10 años", "lagos de agua dulce", "2 metros", "verde oscuro", "se alimentan de peces", "acuatica-terrestre")
b= objeto_carnivoro.instintos()
objeto_insectos= Insectos("cocuyo", "1 año", "arboles", "1,5 cm", "negro","desplazamiento aereo")
c= objeto_insectos.alimentacion()
objeto_mamifero= Hervivioros("caballo","5 años","potreros,terenos amplios","5metros de largo","marron con blanco","galope")
d= objeto_mamifero.descanso()
objeto_omnivoros= Omnivoros("pato", "1 año", "lagos", "10 cm", "blanco con verde", "terrestre")
e= objeto_omnivoros.moverse()

#esta opccion es para agregar objetos a la lista
objeto_base_datos.agregar_animal(objeto_acuaticos) 
objeto_base_datos.agregar_animal(objeto_carnivoro) 
objeto_base_datos.agregar_animal(objeto_insectos) 
objeto_base_datos.agregar_animal(objeto_mamifero)
objeto_base_datos.agregar_animal(objeto_omnivoros) 
objeto_base_datos.imprimir_lista_animal()
"""

