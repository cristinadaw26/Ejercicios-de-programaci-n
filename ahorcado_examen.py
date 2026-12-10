SOLUCION = "INFORMATICA"

def ahorcado(intento: str) -> None:
       
    if intento == SOLUCION:
        print("¡Enhorabuena!")
        return

    i = 0

    while i < len(SOLUCION):
        if SOLUCION[i] in intento:
            print(SOLUCION[i], end='')
        else:
            print('_', end='')
        i += 1
print()
