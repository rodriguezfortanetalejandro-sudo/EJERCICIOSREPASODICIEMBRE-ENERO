numero1 = input("Ingrese el primer número: ")
numero2 = input("Ingrese el segundo número: ")
print("Los resultados de las operaciones son las siguientes:")
#suma:
print("Suma: ", int(numero1) + int(numero2))
#resta
print("Resta: ", int(numero1) - int(numero2))
#multiplicacion
print("Multiplicacion:", int(numero1) * int(numero2))
#utilizamos el condicional if para evitar la division entre cero
if int(numero1) == 0 or int(numero2) == 0:
    print("No se puede dividir entre cero")
else:
    print("Division: ", int(numero1) / int(numero2))