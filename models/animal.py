# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

from abc import ABC, abstractmethod

# Ejercicio 7
class Animal(ABC):
    @abstractmethod
    def hacerSonido(self):
        pass

class Perro(Animal):
    def hacerSonido(self):
        print("Guau, guau!")

class Gato(Animal):
    def hacerSonido(self):
        print("Miau, miau!")