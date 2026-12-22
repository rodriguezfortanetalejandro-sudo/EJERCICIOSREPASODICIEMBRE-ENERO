#Definimos la clase persona:
#el def lleva dos guiones bajos en cada lado
class Persona:
    def __init__(self, nombre, edad, dni):
    #self representa el objeto concreto que se esta creando. Es siempre el primer parametro
    #self.nombre etc etc guarda el valor recibido como atributo del objeto
        self.nombre = nombre
        self.edad = edad
        self.dni = dni
    #Ahora creamos un metodo para que al sacarlo fuera pueda leer los datos que le hemos pasado
    def describir(self):
        print(self.nombre, self.edad, self.dni)

#Creamos un objeto
mi_persona1 = Persona("Pepe", 25, "20765432B")
mi_persona2 = Persona("Ana", 26, "2103456A")
mi_persona3= Persona("Rocio", 20, "3212454S")
#Hacemos una llamada al metodo e imprimirá los datos
mi_persona1.describir()
mi_persona2.describir()
mi_persona3.describir()
