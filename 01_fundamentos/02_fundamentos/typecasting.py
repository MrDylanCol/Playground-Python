"""
numero = "4000"

numero = int(numero)

print(numero)
"""

"""
dato = "550"

try:
    edad = int(dato)
    print("Conversión exitosa:", edad)
except ValueError:
    print("No se puede convertir a número")
 """

"""
def unidades_inventario(cantidad: str) -> int | None:
    try:
        numero: int = int(cantidad)
    except ValueError:
        return None

    if numero >= 0:
        return numero
   
    return None


print(unidades_inventario(-11))

"""

"""
def ingrese(texto: str) -> float | None:
    try:
        precio = float(texto)
    except ValueError:
        return None
    
    if precio <=0:
        return None

    return precio

print(ingrese("-1"))


while True:
    entrada: str = input("Escribe tu edad: ")
    precio = ingrese(entrada)

    if precio is not None:
        break

    print("Numero inválido. Intenta de nuevo.")

print(f"Registrado: {precio}")

"""


"""
def convertidor(porcentaje: str) -> float | None:
    try:
        numero = float(porcentaje)
        if 0 <= numero <=100:
            return numero
        
        return None
    
    except ValueError:
        return None

print(convertidor("15.5"))

"""

"""
def nombre(texto_entrada: str) -> str | None:
    texto = texto_entrada.strip()
    
    if not texto:
        return None

    return texto

print(nombre(""))
"""
"""
catalogo = {"mouse": 10, "teclado": 4}

def comprobar(stock: dict[str, int], producto: str, cantidad: int) -> bool:
    
     disponible = stock.get(producto, 0)

     if cantidad <= 0 or disponible < cantidad:
          return False
    
     return True

print(comprobar(catalogo, "mouse", 1))
"""

# catalogo = {"mouse": 10, "teclado": 4}

"""
def comprobar(stock: dict[str, int], producto: str, delta: int) -> bool:
    if delta == 0:
        return False

    if producto not in stock and delta < 0:
        return False

    nuevo_stock = stock.get(producto, 0) + delta
    
    if nuevo_stock < 0:
        return False
    else:
        stock[producto] = nuevo_stock
        return True

print(comprobar(catalogo, "mouse", -20))
"""

"""
def pedir_precio() -> float:
    while True:
        entrada = input("Ingrese un numero")

        try:
            precio = float(entrada)
        except ValueError:
            print("No valido")
            continue

        if precio <= 0:
            print("No permitido")
            continue

        return precio

precio = pedir_precio()

print(precio)

"""
stock = {"mouse": 10, "teclado": 4}
ventas = ("teclado", 2)

stock["monitor"] = 7

historial = []

historial.append(ventas)

print(historial[-1])

producto, venta = ventas
print(producto, venta)