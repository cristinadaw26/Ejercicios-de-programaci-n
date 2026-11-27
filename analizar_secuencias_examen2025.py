"""
Define una función pura llamada analizar_secuencias con la siguiente signatura:
analizar_secuencias(lista: list[list[int]]) -> list[tuple[int, int, int]]
que reciba una lista de listas de números enteros y, para cada sublista, devuelva una tupla (longitud, suma, máximo).
Ejemplo:

>>> analizar_secuencias([1,2,3,], [5,1])
[(3,6,3), (2,6,5)]
"""

def analizar_secuencias(lista: list[list[int]]) -> list[tuple[int, int, int]]