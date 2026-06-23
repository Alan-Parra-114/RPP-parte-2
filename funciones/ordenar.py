def ordenarepecies(lista):
    """
    Esta funcion nos permite ordenar una lista de menor a mayor 
    por medio del algoritmo de ordenamiento llamado Burbujeo , 
    esto lo que hace es ir revisando si cada numero de la lista
    es menor que al que tienen adelante
    """
    x=len(lista)
    for i in range(x - 1):
        for j in range(x - 1 - i):
            if lista[j] > lista[j+1]:
                lista[j],lista[j+1]=lista[j+1],lista[j]
    for i in range(len(lista)):
        print(lista[i])