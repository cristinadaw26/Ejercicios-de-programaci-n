"""
EJERCICIOS NUEVOS (mismo estilo que los de clase)

Parte A: programas estructurados (input, if/elif, while, try/except)
Parte B: funciones (procedimental, recursión con función auxiliar)
Parte C: cosas con trampa (parámetros por defecto, lambda, match)

Cada ejercicio tiene su enunciado y una solución. Intenta hacerlo
primero sin mirar la solución.
"""

# =====================================================================
# PARTE A: ESTRUCTURADA
# =====================================================================

"""
A1. Escribir un programa que pida al usuario un número entero
y que imprima «Positivo» si es mayor que 0, «Negativo» si es
menor que 0 y «Cero» en caso contrario.
"""

numero = int(input('Introduzca un número: '))

if numero > 0:
    print('Positivo')
elif numero < 0:
    print('Negativo')
else:
    print('Cero')


"""
A2. Escribir un programa que pida al usuario una nota entre 0 y 10
e imprima la calificación:
    - menos de 5: «Suspenso»
    - de 5 a menos de 7: «Aprobado»
    - de 7 a menos de 9: «Notable»
    - de 9 a 10: «Sobresaliente»
Si la nota no está entre 0 y 10, debe imprimir «Nota incorrecta».
"""

nota = float(input('Introduzca la nota: '))

if nota < 0 or nota > 10:
    print('Nota incorrecta')
elif nota < 5:
    print('Suspenso')
elif nota < 7:
    print('Aprobado')
elif nota < 9:
    print('Notable')
else:
    print('Sobresaliente')


"""
A3. Escribir un programa que pida un número entero positivo n
e imprima la cuenta atrás desde n hasta 0, un número por línea.

Ejemplo (n = 3):
3
2
1
0
"""

try:
    n = int(input('Introduzca un número positivo: '))
    while n >= 0:
        print(n)
        n -= 1
except ValueError:
    print('Ha introducido un valor incorrecto.')


"""
A4. Escribir un programa que vaya pidiendo números enteros por
teclado hasta que el usuario introduzca un 0. Al terminar, debe
mostrar la suma de todos los números introducidos y cuántos
números se han introducido (sin contar el 0 final).
"""

suma: int = 0
cantidad: int = 0
numero: int = -1   # Valor inicial cualquiera distinto de 0

while numero != 0:
    try:
        numero = int(input('Introduzca un número (0 para terminar): '))
        if numero != 0:
            suma += numero
            cantidad += 1
    except ValueError:
        print('Ha introducido un valor incorrecto.')

print('La suma es:', suma)
print('Se han introducido', cantidad, 'números')


"""
A5. Escribir un programa que tenga guardado un número secreto
(por ejemplo, el 42) y le dé al usuario un máximo de 5 intentos
para adivinarlo. Después de cada fallo, debe indicar si el número
secreto es mayor o menor que el introducido. Si acierta, debe
imprimir «¡Correcto!» y terminar; si agota los intentos, debe
imprimir «Lo siento, el número era 42».
"""

SECRETO = 42
INTENTOS = 5

i: int = 0
acertado: bool = False

while i < INTENTOS and not acertado:
    try:
        intento = int(input('Adivine el número: '))
        i += 1
        if intento == SECRETO:
            acertado = True
        elif intento < SECRETO:
            print('El número secreto es mayor.')
        else:
            print('El número secreto es menor.')
    except ValueError:
        print('Ha introducido un valor incorrecto.')

if acertado:
    print('¡Correcto!')
else:
    print('Lo siento, el número era', SECRETO)


# =====================================================================
# PARTE B: PROCEDIMENTAL
# =====================================================================

"""
B1. Escribir una función rectangulo(base, altura) que imprima
un rectángulo de asteriscos con la base y la altura indicadas.

>>> rectangulo(5, 3)
*****
*****
*****
"""

def rectangulo(base: int, altura: int) -> None:
    i = 0
    while i < altura:
        print('*' * base)
        i += 1


"""
B2. Escribir una función triangulo(n) que imprima un triángulo
rectángulo de n filas, donde la fila i tiene i asteriscos.
Hacerlo de dos formas: con un bucle y con recursión
(usando una función auxiliar).

>>> triangulo(4)
*
**
***
****
"""

def triangulo(n: int) -> None:
    i = 1
    while i <= n:
        print('*' * i)
        i += 1


def triangulo(n: int) -> None:   # Versión recursiva
    def aux(fila: int) -> None:
        if fila > n:
            return
        print('*' * fila)
        aux(fila + 1)
    aux(1)


"""
B3. Escribir una función rombo(n) que imprima un rombo de
asteriscos cuya mitad superior (contando la fila central) tenga
n filas.

>>> rombo(3)
  *
 ***
*****
 ***
  *
"""

def rombo(n: int) -> None:
    anchura = 2 * n - 1
    i = 1
    while i <= n:                       # Mitad superior + fila central
        print(('*' * (2 * i - 1)).center(anchura).rstrip())
        i += 1
    i = n - 1
    while i >= 1:                       # Mitad inferior
        print(('*' * (2 * i - 1)).center(anchura).rstrip())
        i -= 1


"""
B4. Escribir una función eliminar_pares(lista) que reciba una
lista de enteros y la modifique eliminando todos los números pares.
No debe devolver nada.

>>> datos = [1, 2, 3, 4, 5, 6, 7]
>>> eliminar_pares(datos)
>>> print(datos)
[1, 3, 5, 7]
"""

def eliminar_pares(lista: list[int]) -> None:
    i = 0
    while i < len(lista):
        if lista[i] % 2 == 0:
            del lista[i]
        else:
            i += 1


"""
B5. Escribir una función invertir(lista) que reciba una lista y
la modifique dándole la vuelta, sin crear otra lista y sin usar
los métodos reverse() ni la notación lista[::-1].

>>> datos = [1, 2, 3, 4, 5]
>>> invertir(datos)
>>> print(datos)
[5, 4, 3, 2, 1]
"""

def invertir(lista: list) -> None:
    i = 0
    j = len(lista) - 1
    while i < j:
        lista[i], lista[j] = lista[j], lista[i]
        i += 1
        j -= 1


"""
B6. Escribir una función contar(lista, elem) que devuelva
cuántas veces aparece elem en la lista (sin usar count()).

>>> contar([1, 2, 1, 3, 1], 1)
3
>>> contar([1, 2, 3], 7)
0
"""

def contar(lista: list, elem) -> int:
    total = 0
    i = 0
    while i < len(lista):
        if lista[i] == elem:
            total += 1
        i += 1
    return total


"""
B7. Escribir una función suma_digitos(n) que devuelva la suma
de los dígitos de un número entero no negativo. Hacerla de
forma recursiva.

>>> suma_digitos(1234)
10
>>> suma_digitos(7)
7
"""

def suma_digitos(n: int) -> int:
    if n < 10:
        return n
    return n % 10 + suma_digitos(n // 10)


# =====================================================================
# PARTE C: CON TRAMPA
# =====================================================================

"""
C1. ¿Qué imprime este programa? Pensarlo ANTES de ejecutarlo.
¿Por qué? Después, corregir la función para que se comporte
como se espera (compárese con cuidado.py).
"""

def anyadir_mal(elem, lista=[]) -> list:
    lista.append(elem)
    return lista

print(anyadir_mal(1))
print(anyadir_mal(1))
print(anyadir_mal(1))

# Solución: imprime [1], [1, 1] y [1, 1, 1]. El valor por defecto
# [] se crea UNA sola vez, al definir la función, y se reutiliza
# en todas las llamadas. Se arregla con lista=None y creando la
# lista dentro: if lista is None: lista = []


"""
C2. Escribir una función simular_pila(operaciones) que simule
una pila. Recibe una lista de operaciones, cada una de ellas una
tupla ("apilar", valor) o ("desapilar", None), y devuelve el
contenido final de la pila. Desapilar en una pila vacía no hace
nada. Usar match.

>>> simular_pila([("apilar", 4), ("apilar", 7), ("desapilar", None)])
[4]
>>> simular_pila([("apilar", 4), ("apilar", 7), ("desapilar", None), ("apilar", 9)])
[4, 9]
>>> simular_pila([("desapilar", None)])
[]
"""

def simular_pila(operaciones: list[tuple[str, int]]) -> list[int]:
    pila = []
    i = 0
    while i < len(operaciones):
        match operaciones[i]:
            case ("apilar", valor):
                pila.append(valor)
            case ("desapilar", None) if len(pila) > 0:
                del pila[-1]
        i += 1
    return pila


"""
C3. Escribir un programa que pida un número entero y diga si es
múltiplo de 3 o no, usando una función lambda es_multiplo_de_3.
"""

numero = int(input('Introduzca un número: '))

es_multiplo_de_3 = lambda n: n % 3 == 0

if es_multiplo_de_3(numero):
    print('El número', numero, 'es múltiplo de 3')
else:
    print('El número', numero, 'no es múltiplo de 3')


"""
C4. (Ampliación) Escribir una función eliminar_duplicados_consecutivos
que modifique una lista eliminando solo los elementos repetidos que
estén seguidos. Ya la tienes resuelta en ejer6_procedimental.py:
¿qué diferencia hay con eliminar_duplicados? Prueba con
[1, 1, 2, 2, 1, 3, 3] en ambas y compara los resultados.
"""
