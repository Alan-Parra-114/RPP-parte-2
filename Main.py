from funciones.Especificas import *
from funciones.Generales import *
from funciones.ordenar import *


def menu():
    """
    permite mostrar el menu, con las 11 opciones que se pide en el codigo
    """
    print("="*50)
    print("1 - Cargar Avistamientos")
    print("2 - Reporte General de avistamientos")
    print("3 - Zonas con menos del 8 porciento de impacto bioambienta")
    print("4 - Zonas con menos del 12 porciento de impacto bioambienta")
    print("5 - Zonas con menos del 18 porciento de impacto bioambienta")
    print("6 - Zonas de Alta Densidad")
    print("7 - Zonas de Densidad Crítica")
    print("8 - Zonas por encima del Promedio Ecológico General")
    print("9 - Zonas con Menor Registro")
    print("10 - Hardcodear Vector de Avistamientos")
    print("11 - Ordenar Especies por Nombre")

abc=["A","B","C","D","E","F","G","H","I","J"]
lista_especies = ["Yaguareté", "Cóndor", "Aguará Guazú", "Puma", "Coatí", "Carayá", "Tapir", "Tucán"]
cargado=False

while True:
    menu()
    opcion=input("Elija alguna de las 11 opciones: ")
    print("="*50)
    if opcion=="1":
        avistamientos=carga()
        cargado=True
    elif opcion=="2":
        if cargado==True:
            reportegeneral(avistamientos)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="3":
        if cargado==True:
            menosporcentaje(avistamientos,8,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="4":
        if cargado==True:
            menosporcentaje(avistamientos,12,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="5":
        if cargado==True:
            menosporcentaje(avistamientos,18,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="6":
        if cargado==True:
            mayordensidad(avistamientos,600,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="7":
        if cargado==True:
            mayordensidad(avistamientos,900,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="8":
        if cargado==True:
            encimapromedio(avistamientos,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="9":
        if cargado==True:
            menorregistro(avistamientos,abc)
        else:
            print("ERROR - debe cargar los avistamientos primero")
    elif opcion=="10":
        avistamientos=[850, 310, 150, 1420, 620, 500, 1100, 95, 2300, 70]
        cargado=True
    elif opcion=="11":
        ordenarepecies(lista_especies)
    else:
        print("ERROR - opcion invalida")





