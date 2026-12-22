#creamos una lista que seria como un array en java, pero estará vacio porque en el menu tenemos que ir rellenandolo
lista = []
#Creamos una variable llamada opcion la cual la inicializamos a 0.
opcion = 0

#Dentro del while tendremos que poner la opcion de que sea distinto de 8 ya que es la opcion de salir del menu.
while int(opcion) != 8:
    #Menu:
    print("Menu de opciones:")
    print("1. Agregar un numero")
    print("2. Eliminar un numero")
    print("3.Mostrar todos los numeros almacenados")
    print("4.Calcular la suma de los elementos")
    print("5.Calcular la media de los numeros")
    print("6.Mostrar el numero mayor y el menor")
    print("7. Salir")
    #Pedimos al usuario que introduzca una opcion del menu y la guardamos en la variable opcion.
    opcion = int(input("Seleccione una opcion: "))
    #Hacemos un condicional if para que dependiendo de la opcion que elija el usuario se ejecute una accion u otra.
    if opcion == 1:
        numero = int(input("Ingresa un numero: "))
        lista.append(numero)
        print("El numero ", numero, " ha sido agregado a la lista")
    elif opcion == 2:
        numero = int(input("Ingresa el numero que quieres borrar: "))
        if numero in lista:
            lista.remove(numero)
            print("El numero ", numero, " ha sido eliminado de la lista")
        else:
            print("El numero ", numero, " no esta en la lista")
    elif opcion == 3:
        print("Los numeros almacenados son: ", lista)
    elif opcion == 4:
        suma = sum(lista)
        print("La suma de los elementos es: ", suma)
    elif opcion == 5:
        if len(lista) > 0:
                media = sum(lista) / len(lista)
                print("La media de los numeros es: ", media)
        else:
                print("La lista esta vacia, no se puede calcular la media")
    elif opcion == 6:
        if len(lista) > 0:
            mayor = max(lista)
            menor = min(lista)
            print("El numero mayor es: ", mayor)
            print("El numero menor es: ", menor)
        else:
            print("La lista esta vacia, no se puede calcular el mayor y el menor")
    elif opcion == 7:
        print("saliendo...")
        break
  
