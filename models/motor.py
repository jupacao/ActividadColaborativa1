# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

# Ejercicio 9
class Motor:
    def __init__(self, potencia, tipo):
        self.potencia = potencia
        self.tipo = tipo

    def detalles_motor(self):
        return f"{self.potencia}HP, {self.tipo}"