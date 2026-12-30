import math


def raiz_cuadrada(n):
    if n < 0:
        return "Error: no se puede calcular la raíz cuadrada de un número negativo"
    return math.sqrt(n)


# Pruebas rápidas
print(raiz_cuadrada(16))   # 4.0
print(raiz_cuadrada(25))   # 5.0
print(raiz_cuadrada(-4))   # Error: no se puede calcular la raíz cuadrada de un número negativo