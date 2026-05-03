# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

from .vehiculo import Vehiculo
from .motor import Motor
from .excepciones import ExcesoVelocidadException

# Ejercicio 4
class Coche(Vehiculo):
    
    # Ejercicio 3
    def __init__(self, marca, modelo, anio, potencia_motor, tipo_motor, velocidad=0):
        super().__init__(velocidad)
        
        # Ejercicio 2
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        
        # Ejercicio 9
        self.motor = Motor(potencia_motor, tipo_motor)

    # Ejercicio 2
    def get_marca(self): return self.__marca
    def set_marca(self, marca): self.__marca = marca
    
    def get_modelo(self): return self.__modelo
    def set_modelo(self, modelo): self.__modelo = modelo
    
    def get_anio(self): return self.__anio
    def set_anio(self, anio): self.__anio = anio

    # Ejercicio 1
    def describir(self):
        print(f"Coche: {self.__marca} {self.__modelo}, Año: {self.__anio}")
        print(f"   └─ Motor: {self.motor.detalles_motor()}")

    # Ejercicio 5
    def acelerar(self):
        self.velocidad += 50
        print(f"El Coche {self.__marca} acelera a fondo a {self.velocidad} km/h")

    # Ejercicio 10
    def incrementarVelocidad(self, incremento):
        self.velocidad += incremento
        print(f"La velocidad del {self.__marca} sube a: {self.velocidad} km/h")
        if self.velocidad > 200:
            raise ExcesoVelocidadException(f"¡Alerta! El {self.__marca} excedió el límite de 200 km/h.")