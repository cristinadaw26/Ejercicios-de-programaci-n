def simular_cola(operaciones: list[tuple[str, int]]) -> list[int]:
    """
    Simula una cola FIFO y devuelve una lista con los valores actualmente encolados en orden
    
    >>> simular_cola([("encolar", 4), ("encolar, 7"), ("desencolar" None)])
    [7]
    >>> simular_cola([("encolar", 4), ("encolar, 7"), ("desencolar" None), "encolar", 9])
    [7, 9]
    """
    
    
    