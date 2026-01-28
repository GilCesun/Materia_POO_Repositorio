from Animales import Animal

class Gato(Animal):
    def __init__(self, color:str, alimento_tipo:str, pasos:int, ) -> None:
        super().__init__(color,alimento_tipo,pasos)

    def moverse(self) -> None:
        print(f" el gato avanza {self.get_pasos} al dia")

    def comer(self) -> None:
        print(f" El gato come {self.get_alimento()}")