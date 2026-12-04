def enteros_cubiertos(lista: list[tuple[int, int]]) -> int:
    vistos = []
    i = 0
    
    while i < len(lista):
        inf, sup = lista[i]
        while inf <= sup:
            if inf not in vistos:
                vistos.append(inf)
            inf += 1
        i += 1
    return len(vistos)
        