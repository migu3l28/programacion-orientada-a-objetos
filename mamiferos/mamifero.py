from seres_vivos.ser_vivo import SerVivo

#Sintaxis para heredar de una clase padre (SerVivo) a una clase hija (Mamifero).

class Mamifero(SerVivo):
    def __init__(self, nombre, edad, especie, habitat, pelaje, gestacion_meses):
        super().__init__(nombre, edad, especie, habitat) #Llamamos al constructor de la clase padre para inicializar los atributos heredados.
        self.pelaje = pelaje
        self.gestacion_meses = gestacion_meses
        self.amamantar = False


    def alimentarse(self):
        if self.amamantar:
            print(f"{self.nombre} se está alimentando con leche materna.")
        else:
            print(f"{self.nombre} esta buscando comida.")

    def dar_a_luz(self):
        if self.vivo:
            print(f"{self.nombre} da a luz despues de {self.gestacion_meses} meses de gestación.")
        else:
            print(f"{self.nombre} no puede dar a luz porque no está vivo.") 

    def mostrar_info(self):
        info_base = super().mostrar_info()
        return print(
            f"{info_base}\n\
                Pelaje: {self.pelaje}\n\
                Meses de gestación: {self.gestacion_meses}"
        )
    