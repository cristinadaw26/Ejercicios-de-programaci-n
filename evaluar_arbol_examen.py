"""
Diseñar una función pura recursiva llamada evaluar_arbol  con la siguiente signatura:

evaluar_arbol(exp: list) -> int

que reciba un árbol sintáctico representado mediante listas anidadas, donde cada nodo interno es una cadena que representa una operación a realizar("+", "-", o "*") y sus hijos son números enteros o más subárboles.

La función debe evaluar completamente el árbol y devolver el resultado numérico.

Ejemplo:

>>> evaluar_arbol(["+", ["*", 2, 3], 5])
11

>>> evaluar_arbol(["+", ["-", 4, ["*", 2, 3]], 5])
3
"""

def evaluar_arbol(exp: list|int) -> int:
    if type(exp) == int:
        return exp
    op0, op1, op2 = exp
    op1 = evaluar_arbol(op1)
    op2 = evaluar_arbol(op2)
    match op:
        case '+': return op1 + op2
        case '-': return op1 - op2
        case '*': return op1 * op2
        case _: raise ValueError('Operador incorrecto')

    