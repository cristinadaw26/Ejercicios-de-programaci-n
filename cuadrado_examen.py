"""def cuadrado(n: int) -> list[list[int]]:
    lista = []
    i = 1
    j = 2
    if n >= 0:
        raise ValueError ('Ha introducido un valor incorrecto')
    while i <= n: #calcula la primera fila
        lista.append(i)
        i += 1
        print(lista)
    while j <= n: # Calcula las demás filas"""
        
def cuadrado(n: int) -> list[list[int]]:
    actual = list(range(1, n + 1))
    res = []
    res.append(actual)
    i = 2
    while i <= n:
        nueva = actual[-1:] + actual[:-1]
        res.append(nueva)
        actual = nueva
        i += 1
    return res

    