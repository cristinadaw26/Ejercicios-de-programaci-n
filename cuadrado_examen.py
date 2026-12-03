def cuadrado(n: int) -> list[list[int]]:
    lista = []
    i = 1
    j = 2
    if n >= 0:
        raise ValueError ('Ha introducido un valor incorrecto')
    while i <= n: #calcula la primera fila
        lista.append(i)
        i += 1
        print(lista)
    while j <= n: # Calcula las demás filas
    
