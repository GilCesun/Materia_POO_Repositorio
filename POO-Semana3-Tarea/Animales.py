class Animal:

    def __init__(self, color: str, alimento_tipo: str, pasos:int) -> None:
        self.__color = color
        self.__alimento_tipo = alimento_tipo
        self.__pasos=pasos

    def get_color(self) -> str:
        return self.__color

    def get_alimento(self) -> str:
        return self.__alimento_tipo

    def get_pasos(self) -> int:
        return self.__pasos

    def moverse(self) -> None:
        print("Movimiento")

    def comer(self) -> None:
        print("Alimento")