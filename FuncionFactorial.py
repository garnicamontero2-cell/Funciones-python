def factorial(n):
    if n < 0:
        return "Error: no existe el factorial de un número negativo"
    if n == 0 or n == 1:
        return 1
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


# Pruebas rápidas
print(factorial(5))   # 120
print(factorial(0))   # 1
print(factorial(-3))  # Error: no existe el factorial de un número negativos