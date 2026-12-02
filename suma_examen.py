def suma2(lista: list[int], total: int) -> list[int]:
    """Busca dos números de la lista que sumen el total."""


i = 0

while i < len(lista):
    j = i + 1
    while j < len(lista):
        if lista[i] + lista[j] == total:
            return [lista[i], lista[j]]
        j += 1
    i += 1
return []
