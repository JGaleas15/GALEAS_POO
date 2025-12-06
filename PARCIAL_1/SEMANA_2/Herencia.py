class A:  # defino la clase A
    def metodo_a(self):  # creo el metodo metodo_a)
        print("Soy A")  # muestro Soy A

class B:  # defino la clase B
    def metodo_b(self):  # creo el metodo metodo_b
        print("Soy B")  # muestro Soy B

class C(A, B):  # defino la clase C y heredo de A y B
    pass  # no agrego nada nuevo, solo heredo

c = C()  # creo un objeto c de la clase C
c.metodo_a()  # ejecuto metodo_a heredado de A
c.metodo_b()  # ejecuto metodo_b heredado de B