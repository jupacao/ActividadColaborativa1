# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro
# Ejercicios 4 y 5

# Ejercicio 4
class Vehiculo:
    def __init__(self, velocidad=0):
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 10
        print(f"Vehículo acelerando a {self.velocidad} km/h")