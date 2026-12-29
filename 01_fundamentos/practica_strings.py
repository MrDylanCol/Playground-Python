
frase1 = "  Practicando Python  "

frase1 = frase1.strip()  # Elimina espacios al inicio y al final
print(frase1) # "Practicando Python"

frase2 = "Practicando Python"

frase2 = frase2.upper() # Pone todo el texto en mayusculas
print(frase2) # "PRACTICANDO PYTHON"

frase3 = "Practicando Python Mañana"

frase3 = frase3.replace("Mañana", "Hoy") # Reemplaza el texto "Mañana" por "Hoy"
print(frase3) # "Practicando Python Hoy"

frase4 = "    practicando python ayer    "
resultado = frase4.replace("ayer", "hoy").strip().upper() # Utilizando todos
print(resultado)

