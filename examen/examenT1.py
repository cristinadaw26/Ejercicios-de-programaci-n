"""Opción A (la mía)"""

#Palíndromo recursivo:

def es_palindromo(lista: list) -> bool:
    """Comprueba si una lista es un palindromo"""
    if lista == []:         # Caso base
        return True
    if lista[0] != lista[-1]:
        return False
    return es_palindromo(lista[1:-1])
         
# Clasificar notas

def clasificar_notas(estudiantes: list[tuple[str, float]])-> list[tuple[str, list[str]]]:
    susp, aprob, sob  = [],[],[]
    i = 0
    while i < len(estudiantes):
        nombre, nota = estudiantes[i]
        if nota < 5.0:
            susp.append(nombre)
        elif nota < 9:
            aprob.append(nombre)
        else:
            sob.append(nombre)
        i += 1
    return [('Susp', susp), ('Apob', aprob), ('Sob', sob)]

# Anagramas

def son_anagramas(palabra1: str, palabra2: str) -> bool:
    palabra1 = sorted(list(''.join(palabra1.lower().split())))
    palabra2 = sorted(list(''.join(palabra2.lower().split())))
    return palabra1 == palabra2
    
# Matriz triangular superior

def es_triangular_superior(matriz:list[list[int]]) -> bool:
    i = 0			# Cuenta las filas
    while i < len(matriz):
        j = o		# Cuenta las columnas
        while j < len(matriz[i]):
            if i == j:
                break
            if matriz[i][j] != 0:
                return Flase
            j += 1
        i += 1
    return True
    
""" Opción B"""

# Evaluar postfija

def evaluar_postfija(expresion: str) -> int:
    pila = []
    exp = expresion.split()
    i = 0
    while i < pila:
        token = exp[i]
        match token:
            case '+':
                op1 = pila.pop()
                op2 = pila.pop()
                res = op1 + op2
                pila.append(res)
            case '-':
                op1 = pila.pop()
                op2 = pila.pop()
                res = op2 - op1
                pila.append(res)
            case '*':
                op1 = pila.pop()
                op2 = pila.pop()
                res = op1 * op2
                pila.append(res)
            case '_':
                pila.append(int(token))
        i += 1
    return pila.pop()

# Mezcla ordenada (pura y recursiva)

def mezclar_ordenadas(list1: list[int], list2: list[int]) -> list[int]:
    if list1 == []:			# Caso base
        return list2[:]		# "[:] Crea una copia de list2 en este caso"
    if list2 == []:
        return list1[:]		#Caso base
    if list1[0] <= list2[0]:
        return [list1[0]] + mezclar_ordenadas(list1[1:], list2)
    return [list2[0]] + mezclar_ordenadas(list1, list2[1:])

# Rotar lista

def rotar(lista: list, k: int) -> list:
    if lista == []:
        return []
    res = lista[:]
    if k > 0:
        while k > 0:
            e  =  res.pop()
            res.insert(0, e)		# Operación mutante
            k -= 1
    else:
        while k < 0:
            e = res.pop(0)
            res.append(e)
            k += 1
    return res

# Paridad alternante

def es_alternante(secuencia:list[int]) -> bool:
    
    if len(secuencia) <= 1:
        return True
    while i < len(secuencia)  - 1:
        if secuencia[i] % 2 == secuencia[i + 1] % 2:
            return False
        i += 1
    return True
    

        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    