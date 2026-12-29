""" Repetir un número exacto de veces range()

Range empieza en 1 y frena antes del 4
for numero in range(1,4):
    print(f"Vuelta {numero}")
"""    
"""
# Recorrer cada elemento de una lista
precios = [100, 250, 300]
total = 0

for precio in precios:
    total = total + precio

print(total)
"""
"""
# While se repite mientras se cumple una condición
intentos = 3

while intentos > 0:
    print(f"Te quedan {intentos} intentos")
    intentos -=1 # Tenemos que cerrar el ciclo por que si no nunca termina

print("Sin intentos")

"""

"""
# Micro-Ejercicio

# For

gastos = [12000, 5500, 30000, 8000, 15000]
total = 0

for cifra in gastos:
    if cifra > 10000:
        total += cifra

print(total)
"""

# While
"""
clave_secreta = "python123"

textO = input("Ingrese su contraseña: ")

while textO != clave_secreta:
    print("Incorrecta")
    textO =input("Ingrese su contraseña: ")

print("Bienvenido")

""" 


# Mejor forma 1
"""
clave_secreta = "python123"

while True:
    if input("Ingrese su contraseña: ") == clave_secreta:
        print("Bienvenido")
        break
    print("Incorrecta")

"""

# Mejor forma 2
clave_secreta = "python123"

while(intento := input("Ingrese su contaseña ")) != clave_secreta: # Utilizando el operador Morsa
    print("Incorrecta")

print("Bienvenida")
