from mamiferos.mamifero import Mamifero 

class Persona(Mamifero):
    def __init__(self, nombre, edad, idioma, ocupacion, especie='Humano', habitat='Terrestre', pelaje='Piel',\
        gestacion_meses=9):
        super().__init__(nombre, edad, especie, habitat, pelaje, gestacion_meses)
        self.idioma = idioma
        self.ocupacion = ocupacion

    #Comportamiento específico de la clase Persona
    def alimentarse(self):
        return print(f"{self.nombre} se está alimentando con comida preparada.")    
    
    def comunicarse(self):
        return print(f"{self.nombre} se está comunicando en {self.idioma}.")
    
    def trabajar(self):
        return print(f"{self.nombre} está trabajando como {self.ocupacion}.")
    def mostrar_info(self):
        info_base = super().mostrar_info()
        return print(
            f"{info_base}\n\
                Idioma: {self.idioma}\n\
                Ocupación: {self.ocupacion}"
        )

        