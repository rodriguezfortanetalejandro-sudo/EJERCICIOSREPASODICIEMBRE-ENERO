#Creamos una lista que guarda nombres
lista = ["ana","pepe","alex","rocio"]
#Creamos la variable que pida el nombre al usuario
nombre= input("Introduce un nombre: ")
print(nombre)
#Creamos el if para comprobar si el nombre esta en la lista
if nombre in lista:
    print("El nombre esta en la lista")
    #creamos el lista.index(nombre) para que busque dentro de lista el nombre que hemos introducido e indique en que posicion se encuentra
    #Recordar que se cuenta desde el indice 0 es decir ana es el 0, pepe es el 1...
    print("Se encuentra en la posicion: ", lista.index(nombre))
else:
    print("El nombre no esta en la lista")
