class Calculadora:  # defino la clase Calculadora
    def sumar(self, a, b):  # creo el metodo sumar con dos parámetros
        return a + b  # devuelvo la suma de a y b

calc = Calculadora()  # creo un objeto calc de la clase Calculadora)
print(calc.sumar(2, 3))  # (ejecuto sumar con 2 y 3, muestro 5)