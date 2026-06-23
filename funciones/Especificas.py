def carga():
    """
    esta funcion permite el ingreso de solamente 8 numeros enteros
    que seran almacenados en una lista y una vez ingresados seran 
    retornados por medio de la propia funcion
    """
    x=0
    while x < 8:
        lista=[0]
        lista*=8
        esnumero=True
        numero=input("Ingrese la cantidad de avistamientos:")
        for i in numero:
            if i not in "0123456789":
                esnumero=False
        if esnumero==False:
            print("ERROR - solo se permite el ingreso de numeros")
        else:
            lista[x]=int(numero)
            x+=1
    return(lista)

def reportegeneral(lista,abc):
    """
    Esta funcion permite mostrar el porcentaje que tiene cada numero de la lista 
    respecto al total general y permite saber la suma total de todos los numeros 
    de la misma
    """
    suma=0
    for i in range(len(lista)):
        porcentaje1=porcentaje(lista,lista[i])
        print("La categoria",abc[i],"tiene:",lista[i],"avistamiento, con un porcentaje de:",porcentaje1)
        suma+=lista[i]
    print("En total hay",len(lista),"zonas activas, sumando un total de:",suma,"avistamientos")

def porcentaje(lista,x):
    """
    Esta funcion permite calcular el que porcentaje tiene un numero
    (el numero x) respecto a toda la lista
    """
    suma=0
    for i in lista:
        suma+=i
    return (x*100)/suma

def promedio(lista):
    """
    Nos permite saber el promedio de la lista ingresada
    """
    suma=0
    for i in lista:
        suma+=i
    return suma/len(lista)

def numeromenor(lista):
    """
    Nos permite saber el numero menor de una lista
    """
    nummenor=lista[0]
    for i in range(len(lista)):
        if lista[i] < nummenor:
            nummenor=lista[i]
    return nummenor


