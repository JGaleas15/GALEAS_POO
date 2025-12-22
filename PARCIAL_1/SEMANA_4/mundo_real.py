
# Comienzo definiendo mi clase Libro para modelar los objetos básicos del sistema
class Libro:
    """Clase para representar cada libro individualmente."""

    # Defino el constructor para inicializar los atributos de cada libro que cree
    def __init__(self, titulo, autor):
        self.titulo = titulo  # Guardo el título que recibo
        self.autor = autor  # Guardo el autor que recibo
        # Establezco por defecto que el libro no está prestado al inicio
        self.prestado = False

        # Implemento este metodo para decidir cómo quiero que se vea el libro al imprimirlo

    def __str__(self):
        estado = "Prestado" if self.prestado else "Disponible"
        return f"'{self.titulo}' de {self.autor} ({estado})"


# Ahora creo mi clase Biblioteca, que funcionará como el gestor de los libros
class Biblioteca:
    """Clase que gestionará la colección y las acciones de los libros."""

    # En el constructor de la biblioteca, preparo una lista vacía para mi catálogo
    def __init__(self):
        self.catalogo = []

    # Creo un metodo para poder añadir objetos de tipo 'Libro' a mi lista
    def agregar_libro(self, libro):
        self.catalogo.append(libro)
        print(f"He registrado el libro: {libro.titulo}")

    # Aquí defino la lógica para prestar un libro buscando por su nombre
    def prestar_libro(self, titulo_buscado):
        # Recorro mi lista de objetos para buscar el que coincida con el título
        for libro in self.catalogo:
            if libro.titulo == titulo_buscado:
                # Si lo encuentro y no está prestado, cambio su estado interno
                if not libro.prestado:
                    libro.prestado = True
                    print(f"Éxito: Se ha prestado '{libro.titulo}'.")
                else:
                    print(f"Aviso: El libro '{libro.titulo}' ya se encuentra prestado.")
                return
        print(f"Error: No encontré el libro '{titulo_buscado}' en mi catálogo.")

    # Finalmente, creo un metodo para visualizar
    def mostrar_inventario(self):
        print("\nMi Inventario Actual ")
        for libro in self.catalogo:
            print(libro)


# --- Aquí empiezo a ejecutar y probar mi lógica ---

# Primero, instancio mi objeto principal: la biblioteca
mi_biblioteca = Biblioteca()

# Luego, creo un par de objetos específicos (instancias de la clase Libro)
libro_a = Libro("Cien años de soledad", "Gabriel García Márquez")
libro_b = Libro("1984", "George Orwell")

# Agrego estos libros a mi biblioteca para que interactúen entre sí
mi_biblioteca.agregar_libro(libro_a)
mi_biblioteca.agregar_libro(libro_b)

# Pruebo mi sistema mostrando el inventario y realizando un préstamo
mi_biblioteca.mostrar_inventario()
mi_biblioteca.prestar_libro("1984")
mi_biblioteca.mostrar_inventario()