from Clase_Gato import Gato
from Clase_Perro import Perro

if __name__ == '__main__': #Se usa para indicar que este es el archivo main y es lo que se ejecutara y aparecera en consola

    gato = Gato("anaranjado", "Croquetas de gato", 1234)
    perro = Perro("cafe", "Croquetas de perro", 3232, "Mixto")

    listaAnimales = [gato, perro]

    for animal in listaAnimales:
        animal.comer()

