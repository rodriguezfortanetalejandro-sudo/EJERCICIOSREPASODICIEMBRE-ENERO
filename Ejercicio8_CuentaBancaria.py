#Creamos la clase cuentabancaria
class CuentaBancaria:
    #definimos los objetos que va a tener dicha clase
    def __init__(self, titular, saldo):
            self.titular = titular
            self.saldo = saldo
    #Ahora creamos un metodo para poder llamarlo
    def ingresardinero(self):
          self.saldo += 200
          print(self.saldo)

    #Metodo para retirar dinero
    def retirardinero(self):
          cantidad = 50
          if cantidad > self.saldo:
                print("Saldo insuficiente")
          else:
                self.saldo -= cantidad
                print(self.saldo)

    #Metodo para consultar saldo
    def consultarsaldo(self):
          print(self.saldo)

#Creamos los objetos
mi_CuentaBancaria = CuentaBancaria("Alejandro", 500)

mi_CuentaBancaria.ingresardinero()
mi_CuentaBancaria.retirardinero()
mi_CuentaBancaria.consultarsaldo()


