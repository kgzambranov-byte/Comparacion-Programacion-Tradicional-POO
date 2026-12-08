# Programa principal de gestion de mascotas
from mascota import Mascota

# Crear dos objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

# Mostrar informacion de la primera mascota
print("=== PRIMERA MASCOTA ===")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar informacion de la segunda mascota
print("\n=== SEGUNDA MASCOTA ===")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
