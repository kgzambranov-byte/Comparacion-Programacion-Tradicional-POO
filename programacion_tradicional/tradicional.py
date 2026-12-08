
# Clase que representa una mascota
class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "hace: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "hace: ¡Miau miau!")
        else:
            print(self.nombre, "hace un sonido.")
