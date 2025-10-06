from enum import Enum

# Enumerado para los colores
class Color(Enum):
    BLANCO = "blanco"
    NEGRO = "negro"
    ROJO = "rojo"
    NARANJA = "naranja"
    AMARILLO = "amarillo"
    VERDE = "verde"
    AZUL = "azul"
    VIOLETA = "violeta"

# Clase para el tipo de combustible
class TipoCombustible:
    def __init__(self, id_tipo_combustible, tipo_combustible):
        self.id_tipo_combustible = id_tipo_combustible
        self.tipo_combustible = tipo_combustible
    
    def __str__(self):
        return self.tipo_combustible

# Clase para el tipo de automóvil
class TipoAutomovil:
    def __init__(self, id_tipo_automovil, tipo_automovil):
        self.id_tipo_automovil = id_tipo_automovil
        self.tipo_automovil = tipo_automovil
    
    def __str__(self):
        return self.tipo_automovil

# Clase principal Automóvil
class Automovil:
    def __init__(self, marca, modelo, motor, tipo_combustible, tipo_automovil, 
                 numero_puertas, cantidad_asientos, velocidad_maxima, color, velocidad_actual=0):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor  # en litros
        self.tipo_combustible = tipo_combustible
        self.tipo_automovil = tipo_automovil
        self.numero_puertas = numero_puertas
        self.cantidad_asientos = cantidad_asientos
        self.velocidad_maxima = velocidad_maxima  # km/h
        self.color = color
        self.velocidad_actual = velocidad_actual  # km/h
    
    # Métodos GET
    def get_marca(self):
        return self.marca
    
    def get_modelo(self):
        return self.modelo
    
    def get_motor(self):
        return self.motor
    
    def get_tipo_combustible(self):
        return self.tipo_combustible
    
    def get_tipo_automovil(self):
        return self.tipo_automovil
    
    def get_numero_puertas(self):
        return self.numero_puertas
    
    def get_cantidad_asientos(self):
        return self.cantidad_asientos
    
    def get_velocidad_maxima(self):
        return self.velocidad_maxima
    
    def get_color(self):
        return self.color
    
    def get_velocidad_actual(self):
        return self.velocidad_actual
    
    # Métodos SET
    def set_marca(self, marca):
        self.marca = marca
    
    def set_modelo(self, modelo):
        self.modelo = modelo
    
    def set_motor(self, motor):
        self.motor = motor
    
    def set_tipo_combustible(self, tipo_combustible):
        self.tipo_combustible = tipo_combustible
    
    def set_tipo_automovil(self, tipo_automovil):
        self.tipo_automovil = tipo_automovil
    
    def set_numero_puertas(self, numero_puertas):
        self.numero_puertas = numero_puertas
    
    def set_cantidad_asientos(self, cantidad_asientos):
        self.cantidad_asientos = cantidad_asientos
    
    def set_velocidad_maxima(self, velocidad_maxima):
        self.velocidad_maxima = velocidad_maxima
    
    def set_color(self, color):
        self.color = color
    
    def set_velocidad_actual(self, velocidad_actual):
        if velocidad_actual <= self.velocidad_maxima:
            self.velocidad_actual = velocidad_actual
        else:
            print(f"Error: La velocidad actual no puede superar la velocidad máxima ({self.velocidad_maxima} km/h)")
    
    # Método para calcular tiempo estimado de llegada
    def calcular_tiempo_llegada(self, distancia):
        if self.velocidad_actual <= 0:
            return "El vehículo está detenido. No se puede calcular el tiempo de llegada."
        
        tiempo_horas = distancia / self.velocidad_actual
        horas = int(tiempo_horas)
        minutos = int((tiempo_horas - horas) * 60)
        
        return f"{horas} horas y {minutos} minutos"
    
    # Método para mostrar los atributos del automóvil
    def mostrar_informacion(self):
        print("\n" + "=" * 50)
        print("INFORMACIÓN DEL AUTOMÓVIL")
        print("=" * 50)
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Motor: {self.motor} litros")
        print(f"Tipo de combustible: {self.tipo_combustible}")
        print(f"Tipo de automóvil: {self.tipo_automovil}")
        print(f"Número de puertas: {self.numero_puertas}")
        print(f"Cantidad de asientos: {self.cantidad_asientos}")
        print(f"Velocidad máxima: {self.velocidad_maxima} km/h")
        print(f"Color: {self.color.value}")
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

# Función para seleccionar tipo de combustible
def seleccionar_tipo_combustible():
    print("\nSeleccione el tipo de combustible:")
    print("1. Gasolina")
    print("2. Bioetanol")
    print("3. Diésel")
    print("4. Biodiésel")
    print("5. Gas natural")
    
    while True:
        try:
            opcion = int(input("Opción (1-5): "))
            if opcion == 1:
                return TipoCombustible(1, "Gasolina")
            elif opcion == 2:
                return TipoCombustible(2, "Bioetanol")
            elif opcion == 3:
                return TipoCombustible(3, "Diésel")
            elif opcion == 4:
                return TipoCombustible(4, "Biodiésel")
            elif opcion == 5:
                return TipoCombustible(5, "Gas natural")
            else:
                print("Opción inválida. Por favor, ingrese 1-5.")
        except ValueError:
            print("Por favor, ingrese un número válido.")

# Función para seleccionar tipo de automóvil
def seleccionar_tipo_automovil():
    print("\nSeleccione el tipo de automóvil:")
    print("1. Carro de ciudad")
    print("2. Subcompacto")
    print("3. Compacto")
    print("4. Familiar")
    print("5. Ejecutivo")
    print("6. SUV")
    
    while True:
        try:
            opcion = int(input("Opción (1-6): "))
            if opcion == 1:
                return TipoAutomovil(1, "Carro de ciudad")
            elif opcion == 2:
                return TipoAutomovil(2, "Subcompacto")
            elif opcion == 3:
                return TipoAutomovil(3, "Compacto")
            elif opcion == 4:
                return TipoAutomovil(4, "Familiar")
            elif opcion == 5:
                return TipoAutomovil(5, "Ejecutivo")
            elif opcion == 6:
                return TipoAutomovil(6, "SUV")
            else:
                print("Opción inválida. Por favor, ingrese 1-6.")
        except ValueError:
            print("Por favor, ingrese un número válido.")

# Función para seleccionar color
def seleccionar_color():
    print("\nSeleccione el color:")
    print("1. Blanco")
    print("2. Negro")
    print("3. Rojo")
    print("4. Naranja")
    print("5. Amarillo")
    print("6. Verde")
    print("7. Azul")
    print("8. Violeta")
    
    while True:
        try:
            opcion = int(input("Opción (1-8): "))
            colores = {
                1: Color.BLANCO,
                2: Color.NEGRO,
                3: Color.ROJO,
                4: Color.NARANJA,
                5: Color.AMARILLO,
                6: Color.VERDE,
                7: Color.AZUL,
                8: Color.VIOLETA
            }
            if opcion in colores:
                return colores[opcion]
            else:
                print("Opción inválida. Por favor, ingrese 1-8.")
        except ValueError:
            print("Por favor, ingrese un número válido.")

# Función para crear un automóvil con entrada del usuario
def crear_automovil():
    print("\n" + "=" * 40)
    print("INGRESE DATOS DEL AUTOMÓVIL")
    print("=" * 40)
    
    marca = input("Marca: ")
    
    while True:
        try:
            modelo = int(input("Modelo (año): "))
            if 1900 <= modelo <= 2030:
                break
            else:
                print("Por favor, ingrese un año válido (1900-2030).")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    while True:
        try:
            motor = float(input("Motor (litros): "))
            if motor > 0:
                break
            else:
                print("El motor debe ser mayor a 0.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    tipo_combustible = seleccionar_tipo_combustible()
    tipo_automovil = seleccionar_tipo_automovil()
    
    while True:
        try:
            numero_puertas = int(input("Número de puertas: "))
            if numero_puertas in [2, 3, 4, 5]:
                break
            else:
                print("Por favor, ingrese 2, 3, 4 o 5 puertas.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    while True:
        try:
            cantidad_asientos = int(input("Cantidad de asientos: "))
            if cantidad_asientos >= 1:
                break
            else:
                print("Debe tener al menos 1 asiento.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    while True:
        try:
            velocidad_maxima = int(input("Velocidad máxima (km/h): "))
            if velocidad_maxima > 0:
                break
            else:
                print("La velocidad máxima debe ser mayor a 0.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    color = seleccionar_color()
    
    # Velocidad actual inicial es 0
    velocidad_actual = 0
    
    return Automovil(marca, modelo, motor, tipo_combustible, tipo_automovil,
                    numero_puertas, cantidad_asientos, velocidad_maxima, color, velocidad_actual)

# Programa principal
def main():
    print("🚗" * 20)
    print("       SISTEMA DE GESTIÓN DE AUTOMÓVILES")
    print("🚗" * 20)
    
    # Crear un automóvil
    auto = crear_automovil()
    
    # Mostrar información del automóvil
    auto.mostrar_informacion()
    
    # Establecer velocidad actual a 100 km/h
    print(f"\nEstableciendo velocidad actual a 100 km/h...")
    auto.set_velocidad_actual(100)
    print(f"Velocidad actual establecida: {auto.get_velocidad_actual()} km/h")
    
    # Calcular tiempo estimado de llegada
    while True:
        try:
            distancia = float(input("\nIngrese la distancia a recorrer (km): "))
            if distancia > 0:
                break
            else:
                print("La distancia debe ser mayor a 0.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    tiempo_llegada = auto.calcular_tiempo_llegada(distancia)
    print(f"\n⏰ TIEMPO ESTIMADO DE LLEGADA: {tiempo_llegada}")
    
    # Mostrar información final
    print("\n" + "=" * 50)
    print("RESUMEN FINAL")
    print("=" * 50)
    auto.mostrar_informacion()
    print(f"Distancia recorrida: {distancia} km")
    print(f"Tiempo estimado: {tiempo_llegada}")
    
    print("\n🎯 Programa finalizado!")

# Ejecutar el programa
if __name__ == "__main__":
    main()