#Creamos la clase coche
class coche:
    #definimos sus atributos
    def __init__(self, marca, modelo, velocidad):
            self.marca = marca
            self.modelo = modelo
            self.velocidad = velocidad
            #Ahora creamos un metodo para poder llamarlo con una funcion y saque todos los datos que se pidan
    def describir(self):
            print(self.marca, self.modelo, self.velocidad)

        #creamos el metodo acelerar
    def acelerar(self):
            self.velocidad += 100
            print(self.velocidad)

        #creamos el metodo frenar
    def frenar(self):
            frenar = 30
            if self.velocidad < frenar:
                print("No se puede frenar a 0")
            else:
                self.velocidad -= frenar
                print(self.velocidad)

        #creamos el metodo
    def mostrarvelocidad(self):
            print(self.velocidad)
#Creamos los objetos
mi_coche = coche("Cupra", "Formentor", 300)

mi_coche.acelerar()
mi_coche.frenar()
mi_coche.mostrarvelocidad()
