class Auto:  # defino la clase Auto
    def mover(self):  # creo el metodo mover
        print("Conduzco")  # muestro Conduzco

class Avion:  # defino la clase Avion
    def mover(self):  # creo el metodo mover
        print("Vuelo")  # muestro Vuelo

# (uso polimorfismo: mismo metodo, distinto resultado
for transporte in [Auto(), Avion()]:  # recorro lista con Auto y Avion
    transporte.mover()  # ejecuto mover según el objeto   fin