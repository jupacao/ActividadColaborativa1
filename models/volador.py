# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

from abc import ABC, abstractmethod

# Ejercicio 8
class Volador(ABC):
    @abstractmethod
    def volar(self):
        pass

class Pajaro(Volador):
    def volar(self):
        print("El pájaro aletea para volar.")

class Avion(Volador):
    def volar(self):
        print("El avión enciende turbinas para volar.")