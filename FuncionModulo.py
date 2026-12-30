def modulo(a, b):
    if b == 0:
        return "Error: no se puede calcular el módulo entre 0"
    return a % b


# Pruebas rápidas
print(modulo(10, 3))   # 1
print(modulo(20, 5))   # 0
print(modulo(10, 0))   # Error: no se puede calcular el módulo entre 0