from Animales import Animal # Manera de imporat una clase de otro archivo .py

class Perro(Animal):
    def __init__(self,color:str, alimento_tipo:str, pasos:int, raza:str)->None:
        super().__init__(color,alimento_tipo,pasos)
        self.__raza=raza

    def moverse(self) -> None:

        print(f" el perro avanza {self.get_pasos} al dia")
    def comer(self) -> None:
        print(f" El perro come {self.get_alimento()}")

