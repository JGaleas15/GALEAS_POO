class Caja:  # (defino la clase Caja)
    def __init__(self):  # (inicializo la caja)
        self.__secreto = "Clave guardada"  # (guardo el secreto protegido)

    def abrir(self, clave):  # (defino metodo abrir con clave)
        if clave == "123":  # (si la clave es correcta)
            print(self.__secreto)  # (muestro el secreto)
        else:  # (si la clave es incorrecta)
            print("Acceso denegado")  # (muestro acceso denegado)

caja = Caja()  # (creo un objeto caja de la clase Caja)
caja.abrir("123")  # (intento abrir con clave 123, muestro el secreto)