from seres_vivos.ser_vivo import SerVivo
from mamiferos.mamifero import Mamifero
from personas.persona import Persona

def demostrar_poo():
    print("Demostración de Programación Orientada a Objetos (POO) en Python\n")

    # Crear un ser vivo
    arbol = SerVivo("Arbol", 5, "Planta", "Bosque")
    arbol.mostrar_info()

    #mamifero
    perro = Mamifero("Pancho", 3, "Perro", "Casa", "Corto", 2)
    perro.mostrar_info()

    #persona
    juan = Persona("Juan", 30, "Español", "Ingeniero")
    juan.mostrar_info()

if __name__ == "__main__":
    demostrar_poo()
