"""
def particiones_crecientes(xs: list[int]) -> list[list[int]]:
Recibe una lista de enteros y la divide en una lista de sublistas, donde cada sublista sea una lista estrictamente creciente máxima.

Restricciones:

- Un único recorrido de la lista.
- Sin funciones de orden superior.
- No modificar la lista original.
"""
def particiones_crecientes(xs: list[int]) -> list[list[int]]:
    """Recibe una lista de enteros y la divide en una lista de sublistas, donde cada sublista sea una lista estrictamente creciente máxima."""
    
    resultado: list[list[int]] = []
    i = 0

    while i < len(xs):                                # un único recorrido
        if resultado and xs[i] > resultado[-1][-1]:   # xs[i] sigue la racha creciente
            resultado[-1].append(xs[i])               # se añade a la última sublista
        else:
            resultado.append([xs[i]])                 # se empieza una sublista nueva
        i += 1                                        # se avanza siempre

    return resultado


print(particiones_crecientes([1, 3, 5, 2, 4, 4, 7])) 
# [[1, 3, 5], [2, 4], [4, 7]]
