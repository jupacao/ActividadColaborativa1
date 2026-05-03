# Universidad de Manizales - Programación 1
# Actividad Colaborativa 1
# Autores: Juan Pablo Castro Ocampo, Mariana Orozco López, Kevin David Amaya Navarro

from models.coche import Coche
from models.bicicleta import Bicicleta
from models.vehiculo import Vehiculo
from models.excepciones import ExcesoVelocidadException
from models.animal import Perro, Gato
from models.volador import Pajaro, Avion

if __name__ == "__main__":
    print("\n--- Modelos de Vehículos ---")
    # Ejercicio 1, 2, 3 y 9
    mi_coche = Coche("Toyota", "Corolla", 2020, 150, "Gasolina")
    mi_coche.describir()
    mi_coche.set_anio(2026)

    # Ejercicio 6
    mi_bici = Bicicleta()
    vehiculo_generico = Vehiculo()
    
    flota = [vehiculo_generico, mi_coche, mi_bici]
    for transporte in flota:
        transporte.acelerar()

    # Ejercicio 10
    print("\n--- Manejo de Excepciones ---")
    coche_deportivo = Coche("Ferrari", "F8", 2023, 710, "V8 Twin-Turbo")
    try:
        coche_deportivo.incrementarVelocidad(100)
        coche_deportivo.incrementarVelocidad(110)
    except ExcesoVelocidadException as e:
        print(f"Error Capturado: {e}")

    print("\n--- Clases Abstractas e Interfaces ---")
    # Ejercicio 7
    for animal in [Perro(), Gato()]:
        animal.hacerSonido()
    
    # Ejercicio 8
    for volador in [Pajaro(), Avion()]:
        volador.volar()