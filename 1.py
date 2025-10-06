# Clase para el tipo de planeta
class TipoPlaneta:
    def __init__(self, id_planeta, tipo_planeta):
        self.id_planeta = id_planeta
        self.tipo_planeta = tipo_planeta
    
    def __str__(self):
        return f"{self.tipo_planeta} (ID: {self.id_planeta})"

# Clase principal Planeta
class Planeta:
    def __init__(self, nombre, cantidad_satelites, masa, volumen, diametro, distancia_media_sol, tipo_planeta):
        self.nombre = nombre
        self.cantidad_satelites = cantidad_satelites
        self.masa = masa  # en kilogramos
        self.volumen = volumen  # en kilómetros cúbicos
        self.diametro = diametro  # en kilómetros
        self.distancia_media_sol = distancia_media_sol  # en millones de kilómetros
        self.tipo_planeta = tipo_planeta
    
    # Método para imprimir los atributos del planeta
    def imprimir_informacion(self):
        print("\n" + "=" * 50)
        print("INFORMACIÓN DEL PLANETA")
        print("=" * 50)
        print(f"Nombre: {self.nombre}")
        print(f"Cantidad de satélites: {self.cantidad_satelites}")
        print(f"Masa: {self.masa:.2e} kg")
        print(f"Volumen: {self.volumen:.2e} km³")
        print(f"Diámetro: {self.diametro} km")
        print(f"Distancia media al Sol: {self.distancia_media_sol} millones de km")
        print(f"Tipo de planeta: {self.tipo_planeta}")
    
    # Método para calcular la densidad
    def calcular_densidad(self):
        if self.volumen == 0:
            return 0
        return self.masa / self.volumen
    
    # Método para determinar si es planeta exterior
    def es_planeta_exterior(self):
        # Convertir distancia de millones de km a UA
        # 1 UA = 149,597,870 km = 149.59787 millones de km
        distancia_ua = self.distancia_media_sol / 149.59787
        
        # El cinturón de asteroides está entre 2.1 y 3.4 UA
        # Un planeta es exterior si está más allá de 3.4 UA
        return distancia_ua > 3.4

# Función para seleccionar el tipo de planeta
def seleccionar_tipo_planeta():
    print("\nSeleccione el tipo de planeta:")
    print("1. GASEOSO")
    print("2. TERRESTRE")
    print("3. ENANO")
    
    while True:
        try:
            opcion = int(input("Opción (1-3): "))
            if opcion == 1:
                return TipoPlaneta(1, "GASEOSO")
            elif opcion == 2:
                return TipoPlaneta(2, "TERRESTRE")
            elif opcion == 3:
                return TipoPlaneta(3, "ENANO")
            else:
                print("Opción inválida. Por favor, ingrese 1, 2 o 3.")
        except ValueError:
            print("Por favor, ingrese un número válido.")

# Función para crear un planeta con entrada del usuario
def crear_planeta(numero_planeta):
    print(f"\n{'='*30}")
    print(f"INGRESE DATOS DEL PLANETA {numero_planeta}")
    print(f"{'='*30}")
    
    nombre = input("Nombre: ")
    
    while True:
        try:
            cantidad_satelites = int(input("Cantidad de satélites: "))
            if cantidad_satelites >= 0:
                break
            else:
                print("La cantidad de satélites no puede ser negativa.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")
    
    while True:
        try:
            masa = float(input("Masa (kg): "))
            if masa >= 0:
                break
            else:
                print("La masa no puede ser negativa.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    while True:
        try:
            volumen = float(input("Volumen (km³): "))
            if volumen >= 0:
                break
            else:
                print("El volumen no puede ser negativo.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    while True:
        try:
            diametro = int(input("Diámetro (km): "))
            if diametro > 0:
                break
            else:
                print("El diámetro debe ser mayor a 0.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")
    
    while True:
        try:
            distancia_media_sol = int(input("Distancia media al Sol (millones de km): "))
            if distancia_media_sol > 0:
                break
            else:
                print("La distancia debe ser mayor a 0.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")
    
    # Seleccionar tipo de planeta
    tipo_planeta = seleccionar_tipo_planeta()
    
    return Planeta(nombre, cantidad_satelites, masa, volumen, 
                   diametro, distancia_media_sol, tipo_planeta)

# Función para mostrar los resultados
def mostrar_resultados(planeta1, planeta2):
    print("\n" + "=" * 60)
    print("RESULTADOS DEL SISTEMA SOLAR")
    print("=" * 60)
    
    # Planeta 1
    planeta1.imprimir_informacion()
    densidad1 = planeta1.calcular_densidad()
    es_exterior1 = planeta1.es_planeta_exterior()
    print(f"\nDensidad: {densidad1:.6f} kg/km³")
    print(f"¿Es planeta exterior? {'SÍ' if es_exterior1 else 'NO'}")
    
    # Planeta 2
    planeta2.imprimir_informacion()
    densidad2 = planeta2.calcular_densidad()
    es_exterior2 = planeta2.es_planeta_exterior()
    print(f"\nDensidad: {densidad2:.6f} kg/km³")
    print(f"¿Es planeta exterior? {'SÍ' if es_exterior2 else 'NO'}")

# Programa principal
def main():
    print("🐘" * 20)
    print("       SISTEMA SOLAR - MODELADO DE PLANETAS")
    print("🐘" * 20)
    print("\nEste programa modela planetas del sistema solar.")
    print("A continuación, ingrese los datos para 2 planetas:")
    
    # Crear dos planetas
    planeta1 = crear_planeta(1)
    planeta2 = crear_planeta(2)
    
    # Mostrar resultados
    mostrar_resultados(planeta1, planeta2)
    
    print("\n" + "🎯" * 20)
    print("     PROGRAMA FINALIZADO")
    print("🎯" * 20)

# Ejecutar el programa
if __name__ == "__main__":
    main()