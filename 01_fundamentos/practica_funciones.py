# Calculadora de Envío
"""
def calcular_envio(monto_compra: float , es_premium: bool):
    if  es_premium == True or monto_compra >= 50000:
        envio = 0.0
        return(f"El envio es gratis: {envio}")
    else:
        envio = 5000.0
        return(f"Su envio vale {envio}")

print(calcular_envio(30000, False))
print(calcular_envio(30000, True))
print(calcular_envio(60000, False))

"""

""" Correciones mejores practicas:
Una función deberia de negocio deveberia de devolver el dato puro y no con texto
Hicimos una comparación redundante pues es_premium ya es un booleano
Su deberia de funcionar asi un return
"""
"""

def calcular_envio(monto_compra: float , es_premium: bool) -> float:
    if es_premium or monto_compra > 50000:
        return 0.0
    else:
        return 5000.0

print(calcular_envio(30000, False)) # -> 5000.0
print(calcular_envio(30000, True))  # -> 0.0
print(calcular_envio(60000, False)) # -> 0.0

"""
"""
# Parametros por defecto + Strings

def formatear_precio(monto: float, moneda: str = "COP") -> str:
     monto = float(monto)
     return f"${monto} {moneda}"

print(formatear_precio(12333, "USD"))
"""

# Múltiples retornos(tuple)
"""
def analizar_gastos(gastos: list[float]) -> tuple[float, float]:
    if not gastos:
        return 0.0, 0.0
    else:
        total = float(sum(gastos))
        mayor = float(max(gastos))
        return total, mayor

total, mayor = analizar_gastos([12000, 45000, 8500])
print(f"Total: {total} | Mayor: {mayor}")

"""

"""
def resumen_notas(notas: list[float]) -> tuple[float, float]:
    if not notas:
        return 0.0, 0.0

    minima = float(min(notas))
    promedio = sum(notas) / len(notas)
    return minima, promedio

minima, promedio = resumen_notas([3.4, 4.1, 4.6, 2.0, 1.0])
print(f"Nota más baja: {minima} | Promedio: {promedio}")


def generar_boletin(estudiante: str, notas: list[float]) -> str:
    minima, promedio = resumen_notas(notas)
    estado = "APROBADO" if promedio >= 3.0 else "Reprobado"
    
    return f"Estudiante: {estudiante} | Promedio: {promedio} | Nota mínima: {minima} | Estado: {estado}"

print(generar_boletin("Dylan", [3.4, 4.1, 4.6, 2.0, 1.0]))

"""

"""
# Función args: Permite que una función recibe cualquier cantidad de argumentos
def sumar_todos(*numeros: float) -> float:
    return(sum(numeros))

print(sumar_todos(20, 43, 55, 3000, 4000))

# Función kwargs (Argumentos nombrados variables): Permite recibir cualquier cantidad de pares 'clave=valor' empaquetados en un diccionario ('dict').
def crear_perfil(nombre: str, **datos_extra) -> None:
    print(f"Usuario: {nombre} | Extras: {datos_extra}")

crear_perfil("Dylan", rol="Junior Software", editor= "Neovim", sitema_operatiov= "Linux", deporte="programación", edad=100)
"""
"""

def calcular_promedio_libre(*notas: float) -> float:
    if not notas:
        return 0.0

    promedio = sum(notas) / len(notas)
    return promedio

print(calcular_promedio_libre(3.0, 3.1, 5.0, 4.9))
"""

def crear_etiqueta_producto(nombre: str, **detalles: objetc) -> str:
    if not detalles:
        return f"Producto: {nombre} | Sin detalles adicionales"
       
    return f"Producto: {nombre} | Detalles: {detalles}"

print(crear_etiqueta_producto("Xiaomi HD 4k", color="Red", tipo="Tecnología"))
