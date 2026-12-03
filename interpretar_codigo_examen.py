""" 
Recibe una lista de cadenas de la forma "ACCIÓN:VALOR", donde ACCION representa una acción a realizar y VALOR un número entero sobre el que realizar dicha acción.

Las acciones posibles son:

* suma: sumar 1
* resta: restar 1
* doble: multiplicar por 2.ge
"""

def interpretar_codigos(codigos: list[str]) -> list[int]:
    res = []
    i = 0
    while i < len(codigos):
        accion, valor = codigos[i].split(':')
        valor = int(valor)
        match accion:
            case 'SUMA': 
                valor += 1
            case 'RESTA':
                valor -= 1
            case 'DOBLE':
                valor *= 2
        res.append(valor)
        i += 1
    return res
            
