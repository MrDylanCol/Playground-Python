precio_texto = "15000" # Declaramos como texto
cantidad_texto = "3"

precio = float(precio_texto) # Convertimos en decimales
cantidad = int(cantidad_texto) # Convertimos en entero

subtotal = precio * cantidad # Creamos una variable en la cual se hagan los calculos importantes

descuento = subtotal * 0.10 # Creamos una segunda variable para hacer el calculo en el descuento

total = subtotal - descuento # Creamos una tercera variable en la cual reuna todo eso.

print(f"Total a pagar: ${total}")