numero1 = input("Introduce un numero entero: ")
print("Mostrando todos los numeros pares comprendidos entre 0 y ", numero1)
#Inicializamos el contador de numeros pares a 0
numpar = 0
#Creamos un bucle for el cual recorrera todos los numeros que estan comprendidos entre el 0 y el numero que indique el usuario
#Explicacion del FOR:
#for i: i es la variable que va a ir tomando los valores de cada iteracion del bucle
#in range(0,int(numero1)+ 1): range solamente acepta enteros, asi que tenemos poner el numero que introduce el usuario como int.
# range(0, int(numero1)+1): cogera el rango desde el numero 0 hasta el numero que ha introducido el usuario, con el +1 conseguimos que incluya el numero que introduce el usuario y lo mostrara por pantalla
#  y entrara en el recorrido
for i in range(0, int(numero1) + 1):
    if i % 2 == 0:
        numpar +=1
        print(i)
print("Se han encontrado ", numpar ," numeros pares.")
