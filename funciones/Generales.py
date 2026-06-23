from funciones.Especificas import *


def menosporcentaje(lista,porcentajemenor,abc):
    """
    Esta funcion nos permite saber que numeros tienen un 
    porcentaje a un numero (porcentajemenor) y nos permite saber su 
    categoria
    """
    cargo=False
    for i in range(len(lista)):
        suma=0
        porcentaje1=porcentaje(lista,lista[i])
        if porcentaje1 < porcentajemenor:
            print("La zona",abc[i],"tiene un menos del",porcentajemenor,"de impacto bioambiental, con:",lista[i],"avistamientos")
            cargo=True
            suma+=porcentaje1
    if cargo==False:
        print("ERROR - no hay ninguna zona con menos del",porcentajemenor,"porciento de impacto")
    else:
        print("El porcentaje total de todas estas zonas, da un total de:",suma)

def mayordensidad(lista,mayoravistamiento,abc):
    """
    Esta funcion nos permite saber que numero de la lista tiene
    un numero mayor(mayoravistamiento) y lo muestra en pantalla,
    tambien nos indica la suma total de todos los numeros filtrados
    """
    suma=0
    cargado=False
    print("Las zonas que superan los",mayoravistamiento,"son: ")
    for i in range(len(lista)):
        if lista[i] > mayoravistamiento:
            print("La zona",abc[i],"con:",lista[i],"avistamientos")
            cargado=True
            suma+=lista[i]
    if cargado==False:
        print("ERROR - No hay ninguna zona con mas de",mayoravistamiento)
    else:
        print("La suma total de avistamientos de esta zonas es:",suma)

def encimapromedio(lista,abc):
    """
    Esta funcion nos permite,(por medio de la funcion promedio),saber 
    que numeros superan al promedio y mostrar los mismos, como asi tambien
    mostrar el total acumulado por estos numeros
    """
    suma=0
    promedio1 = promedio(lista)
    print("Las zonas con un porcentaje de avistamientos mayor al promedio general(",promedio1,") son:")
    for i in range(len(lista)):
        if lista[i] > promedio1:
            print("La zona",abc[i],"con una cantidad de avistamientos de:",lista[i])
            x=porcentaje(lista,lista[i])
            suma+=x
    print("El porcentaje total acumulado por estas zonas es de:",suma)

def menorregistro(lista,abc):
    """
    Esta funcion (por medio otra funcion llamada numeromenor) nos permite saber 
    el numero o los menor de una lista y mostrarlos
    """
    nummenor=numeromenor(lista)
    print("La o las zonas con menor impacto son: ")
    for i in range(len(lista)):
        if lista[i] == nummenor:
            x=porcentaje(lista,lista[i])
            print("La zona",abc[i],"con un total de:",lista[i],"avistamientos, y un porcentaje de:",x)
        




    


    















