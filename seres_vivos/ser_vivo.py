class SerVivo():
    def __init__(self, nombre, edad, especie, habitat):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.habitat = habitat
        self.vivo = True

    def alimentarse(self):
        if self.vivo:
            print(f"{self.nombre} se está alimentando.")
        else:
            print(f"{self.nombre} no puede alimentarse porque no está vivo.")

    def respirar(self):
        if self.vivo:
            print(f"{self.nombre} está respirando.")
        else:
            print(f"{self.nombre} no puede respirar porque no está vivo.")

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Especie: {self.especie}")
        print(f"Hábitat: {self.habitat}")
        print(f"Vivo: {'Sí' if self.vivo else 'No'}")  
