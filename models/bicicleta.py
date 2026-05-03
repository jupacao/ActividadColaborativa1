# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

from .vehiculo import Vehiculo

# Ejercicio 4
class Bicicleta(Vehiculo):
    def __init__(self, velocidad=0):
        super().__init__(velocidad)

    # Ejercicio 5
    def acelerar(self):
        self.velocidad += 5
        print(f"La bicicleta pedalea a {self.velocidad} km/h")