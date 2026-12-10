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

    