#Creamos un Diccionario llamado notas
notas = {}
opcion = 0
notas["pepe"] = 7
notas["maria"] = 7

#menu

while int(opcion) != 4:
    print("1.Añadir nuevos alumnos")
    print("2.Consultar la nota del alumno")
    print("3.Mostrar todos los alumnos con sus calificaciones")
    print("4.Salir")
    opcion = int(input("Introduce una opcion: "))

    if opcion == 1:
       alumnombre = input("Introduce el nombre del alumno que quieres añadir: ")
       notaalumno = int(input("Introduce la nota del alumno: "))
       notas[alumnombre] = notaalumno
       
    elif opcion == 2:
        #consultar nota alumno
        alumno = input("Introduce el nombre del alumno que quieres consultar su nota: ")
        if alumno in notas:
            print("La nota del alumno ", alumno, "es: ", notas[alumno])
        else:
            print("El alumno no existe")
    elif opcion ==3:
        #mostrar todos los alumnos con las calificaciones
        for alumno, nota in notas.items():
            print(alumno, nota)
        
    elif opcion ==4:
        #opcion para salir del menu
        print("saliendo del menu...")
    else:
        print("Opcion no valida")
        

