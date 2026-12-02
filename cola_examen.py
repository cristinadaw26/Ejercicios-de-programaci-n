def simular_cola(operaciones: list[tuple[str, int]]) -> list[int]:
    """
    Simula una cola FIFO y devuelve una lista con los valores actualmente encolados en orden
    
    >>> simular_cola([("encolar", 4), ("encolar, 7"), ("desencolar" None)])
    [7]
    >>> simular_cola([("encolar", 4), ("encolar, 7"), ("desencolar" None), "encolar", 9])
    [7, 9]
    """
    cola =  []
    i = 0
    while i < len(operaciones):
        match operaciones[i]:
            case ("encolar", valor):
                cola.append(valor)
            case ("desencolar", None) if len(cola) > 0:
                del cola[0]
        i + 1
    return cola
    
    