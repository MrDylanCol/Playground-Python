# Colecciones

# List , [1, 2, 3], es ordenada, es mutable, permite duplicados, Se usa cuando tines una secuencia de elementos que va a cambiar
#list[1,2,3]

# Tuple (1, 2, 3), es ordenada, no es mutable, permite duplicados, Se usa cuando los datos no deben cambiar, o devolver valores
#tuple(1, 2, 3) 

# Set {1, 2 ,3}, no es ordenada, si es mutable, no permite duplicados

# dict {"a": 1}, si es ordenada, si es mutable, No permite claves duplicadas, pero si valores

# Lista
"""
tareas: list[str] = ["estudiar python", "hacer ejercicio", "leer"]

tareas.append("dormir temprano")
tareas.remove("hacer ejercicio")

print(tareas)
print(tareas[0])

"""

"""
# Tuplas
coordenadas: tuple[float, float] = (6.2442, -75.5812)

latitud, longitud = coordenadas[0] , coordenadas[1] 

# Mejor forma
latitud, longitud = coordenadas
print(latitud, longitud)

coordenadas[0] = 0.0
#     coordenadas[0] = 0.0
#TypeError: 'tuple' object does not support item assignment

"""

"""
evento_a: list[str] = ["ana@mail.com", "luis@mail.com", "ana@mail.com"]
evento_b: list[str] = ["luis@mail.com", "sofia@mail.com", "sofia@mail.com"]

solo_evento_a: set[str] = set(evento_a)
solo_evento_b: set[str] = set(evento_b)

ambos_eventos = solo_evento_a & solo_evento_b
fueron_solo = solo_evento_a - solo_evento_b
todos = solo_evento_a | solo_evento_b

print(ambos_eventos, fueron_solo, todos)

"""
"""
stock: dict[str, int] = {"mouse": 10, "teclado": 5}

stock["monitor"] = 3

stock["mouse"] = 12

print(stock.get("camera", 0))
print(stock)
"""

en_catalogo: list[str] = ["teclado", "mouse", "monitor", "audifonos", "mouse"]
en_bodega: list[str] = ["mouse", "monitor", "silla", "silla"]

def auditar_productos(en_catalogo: list[str], en_bodega: list[str]) -> tuple[set[str], set[str]]:
    en_catalogo_a_mod: set[str] = set(en_catalogo)
    en_bodega_b_mod: set[str] = set(en_bodega)

    return en_catalogo_a_mod & en_bodega_b_mod, en_catalogo_a_mod - en_bodega_b_mod

print(auditar_productos(en_catalogo, en_bodega))