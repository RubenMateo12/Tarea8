# Definir la clase Libro
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def __str__(self):
        return f"Libro(titulo='{self.titulo}', autor='{self.autor}', anio={self.anio})"

# Crear un diccionario (equivalente a HashMap)
biblioteca = {}

# Insertar 10 libros
biblioteca["L1"] = Libro("Cien Años de Soledad", "Gabriel García Márquez", 1967)
biblioteca["L2"] = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 1605)
biblioteca["L3"] = Libro("1984", "George Orwell", 1949)
biblioteca["L4"] = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)
biblioteca["L5"] = Libro("La Sombra del Viento", "Carlos Ruiz Zafón", 2001)
biblioteca["L6"] = Libro("Orgullo y Prejuicio", "Jane Austen", 1813)
biblioteca["L7"] = Libro("Hamlet", "William Shakespeare", 1603)
biblioteca["L8"] = Libro("El Alquimista", "Paulo Coelho", 1988)
biblioteca["L9"] = Libro("Crimen y Castigo", "Fiódor Dostoyevski", 1866)
biblioteca["L10"] = Libro("La Metamorfosis", "Franz Kafka", 1915)

# Mostrar contenido del diccionario
print("Contenido del diccionario:")
for clave, libro in biblioteca.items():
    print(f"{clave} -> {libro}")

# Obtener el valor de dos objetos específicos
print("\nObtener dos libros específicos:")
print("L3 ->", biblioteca["L3"])
print("L7 ->", biblioteca["L7"])

# Eliminar dos objetos
del biblioteca["L2"]
del biblioteca["L5"]

# Mostrar contenido después de eliminar
print("\nContenido después de eliminar L2 y L5:")
for clave, libro in biblioteca.items():
    print(f"{clave} -> {libro}")
