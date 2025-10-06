# Clase Padre: CuentaBancaria
class CuentaBancaria:
    def __init__(self, saldo, tasa_anual):
        self.saldo = saldo
        self.numero_depositos = 0
        self.numero_retiros = 0
        self.tasa_anual = tasa_anual
        self.comision_mensual = 0.0
    
    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            self.numero_depositos += 1
            print(f"✓ Depósito exitoso: ${cantidad:,.2f}")
            return True
        else:
            print("✗ Error: La cantidad a depositar debe ser positiva")
            return False
    
    def retirar(self, cantidad):
        if cantidad <= 0:
            print("✗ Error: La cantidad a retirar debe ser positiva")
            return False
        elif cantidad > self.saldo:
            print(f"✗ Error: Saldo insuficiente. Saldo actual: ${self.saldo:,.2f}")
            return False
        else:
            self.saldo -= cantidad
            self.numero_retiros += 1
            print(f"✓ Retiro exitoso: ${cantidad:,.2f}")
            return True
    
    def calcular_interes_mensual(self):
        interes_mensual = (self.tasa_anual / 12) / 100
        interes = self.saldo * interes_mensual
        self.saldo += interes
        print(f"✓ Interés mensual aplicado: ${interes:,.2f}")
        return interes
    
    def extracto_mensual(self):
        # Aplicar comisión mensual
        self.saldo -= self.comision_mensual
        # Calcular interés
        self.calcular_interes_mensual()
    
    def imprimir(self):
        print("\n" + "=" * 50)
        print("INFORMACIÓN DE LA CUENTA BANCARIA")
        print("=" * 50)
        print(f"Saldo: ${self.saldo:,.2f}")
        print(f"Número de depósitos: {self.numero_depositos}")
        print(f"Número de retiros: {self.numero_retiros}")
        print(f"Tasa anual: {self.tasa_anual}%")
        print(f"Comisión mensual: ${self.comision_mensual:,.2f}")

# Clase Hija: CuentaAhorros
class CuentaAhorros(CuentaBancaria):
    def __init__(self, saldo, tasa_anual):
        super().__init__(saldo, tasa_anual)
        self.activa = self.saldo >= 10000
        self.comision_mensual = 0.0  # Cuentas de ahorro no tienen comisión
    
    def verificar_activa(self):
        self.activa = self.saldo >= 10000
        return self.activa
    
    def retirar(self, cantidad):
        if not self.verificar_activa():
            print("✗ Error: Cuenta inactiva. No se pueden realizar retiros")
            return False
        return super().retirar(cantidad)
    
    def depositar(self, cantidad):
        resultado = super().depositar(cantidad)
        if resultado:
            self.verificar_activa()
        return resultado
    
    def extracto_mensual(self):
        if self.numero_retiros > 4:
            comision_extra = (self.numero_retiros - 4) * 1000
            self.saldo -= comision_extra
            self.comision_mensual = comision_extra
            print(f"✓ Comisión por retiros excedentes: ${comision_extra:,.2f}")
        
        super().extracto_mensual()
        self.verificar_activa()
    
    def imprimir(self):
        super().imprimir()
        print(f"Cuenta activa: {'SÍ' if self.activa else 'NO'}")
        total_transacciones = self.numero_depositos + self.numero_retiros
        print(f"Total transacciones: {total_transacciones}")
        print(f"Estado: {'ACTIVA' if self.activa else 'INACTIVA (mínimo $10,000)'}")

# Clase Hija: CuentaCorriente
class CuentaCorriente(CuentaBancaria):
    def __init__(self, saldo, tasa_anual):
        super().__init__(saldo, tasa_anual)
        self.sobregiro = 0.0
        self.comision_mensual = 10000  # Comisión fija mensual
    
    def retirar(self, cantidad):
        if cantidad <= 0:
            print("✗ Error: La cantidad a retirar debe ser positiva")
            return False
        
        if cantidad > self.saldo:
            # Calcular sobregiro necesario
            sobregiro_necesario = cantidad - self.saldo
            self.sobregiro += sobregiro_necesario
            self.saldo = 0
            self.numero_retiros += 1
            print(f"✓ Retiro con sobregiro exitoso: ${cantidad:,.2f}")
            print(f"  Sobregiro utilizado: ${sobregiro_necesario:,.2f}")
            return True
        else:
            return super().retirar(cantidad)
    
    def depositar(self, cantidad):
        if cantidad > 0:
            # Primero cubrir sobregiro si existe
            if self.sobregiro > 0:
                if cantidad <= self.sobregiro:
                    self.sobregiro -= cantidad
                    print(f"✓ Depósito aplicado al sobregiro: ${cantidad:,.2f}")
                    print(f"  Sobregiro restante: ${self.sobregiro:,.2f}")
                else:
                    excedente = cantidad - self.sobregiro
                    self.saldo += excedente
                    print(f"✓ Depósito: ${cantidad:,.2f}")
                    print(f"  - Cubierto sobregiro: ${self.sobregiro:,.2f}")
                    print(f"  - Saldo aumentado: ${excedente:,.2f}")
                    self.sobregiro = 0
            else:
                self.saldo += cantidad
                print(f"✓ Depósito exitoso: ${cantidad:,.2f}")
            
            self.numero_depositos += 1
            return True
        else:
            print("✗ Error: La cantidad a depositar debe ser positiva")
            return False
    
    def extracto_mensual(self):
        # Aplicar comisión mensual fija
        self.saldo -= self.comision_mensual
        print(f"✓ Comisión mensual aplicada: ${self.comision_mensual:,.2f}")
        
        # Calcular interés
        super().calcular_interes_mensual()
    
    def imprimir(self):
        super().imprimir()
        total_transacciones = self.numero_depositos + self.numero_retiros
        print(f"Total transacciones: {total_transacciones}")
        print(f"Sobregiro actual: ${self.sobregiro:,.2f}")

# Funciones auxiliares para entrada de datos
def obtener_float(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Error: El valor debe ser positivo")
        except ValueError:
            print("Error: Por favor ingrese un número válido")

def obtener_opcion(mensaje, min_val, max_val):
    while True:
        try:
            opcion = int(input(mensaje))
            if min_val <= opcion <= max_val:
                return opcion
            else:
                print(f"Error: Opción debe estar entre {min_val} y {max_val}")
        except ValueError:
            print("Error: Por favor ingrese un número válido")

# Main para Cuenta de Ahorros
def main_cuenta_ahorros():
    print("\n" + "🏦" * 20)
    print("     CUENTA DE AHORROS")
    print("🏦" * 20)
    
    print("\n--- Creación de Cuenta de Ahorros ---")
    saldo_inicial = obtener_float("Ingrese el saldo inicial: $")
    tasa_anual = obtener_float("Ingrese la tasa anual (%): ")
    
    cuenta_ahorros = CuentaAhorros(saldo_inicial, tasa_anual)
    
    print(f"\n✓ Cuenta de ahorros creada exitosamente")
    cuenta_ahorros.imprimir()
    
    # Realizar operaciones
    print("\n--- Realizar Operaciones ---")
    
    # Depósito
    monto_deposito = obtener_float("\nIngrese monto a depositar: $")
    cuenta_ahorros.depositar(monto_deposito)
    
    # Retiro
    monto_retiro = obtener_float("Ingrese monto a retirar: $")
    cuenta_ahorros.retirar(monto_retiro)
    
    # Aplicar extracto mensual
    print("\n--- Aplicando Extracto Mensual ---")
    cuenta_ahorros.extracto_mensual()
    
    # Mostrar resultados finales
    print("\n" + "📊" * 20)
    print("     RESUMEN FINAL - CUENTA AHORROS")
    print("📊" * 20)
    cuenta_ahorros.imprimir()

# Main para Cuenta Corriente
def main_cuenta_corriente():
    print("\n" + "💳" * 20)
    print("     CUENTA CORRIENTE")
    print("💳" * 20)
    
    print("\n--- Creación de Cuenta Corriente ---")
    saldo_inicial = obtener_float("Ingrese el saldo inicial: $")
    tasa_anual = obtener_float("Ingrese la tasa anual (%): ")
    
    cuenta_corriente = CuentaCorriente(saldo_inicial, tasa_anual)
    
    print(f"\n✓ Cuenta corriente creada exitosamente")
    cuenta_corriente.imprimir()
    
    # Realizar operaciones
    print("\n--- Realizar Operaciones ---")
    
    # Depósito
    monto_deposito = obtener_float("\nIngrese monto a depositar: $")
    cuenta_corriente.depositar(monto_deposito)
    
    # Retiro (posible sobregiro)
    monto_retiro = obtener_float("Ingrese monto a retirar: $")
    cuenta_corriente.retirar(monto_retiro)
    
    # Aplicar extracto mensual
    print("\n--- Aplicando Extracto Mensual ---")
    cuenta_corriente.extracto_mensual()
    
    # Mostrar resultados finales
    print("\n" + "📈" * 20)
    print("     RESUMEN FINAL - CUENTA CORRIENTE")
    print("📈" * 20)
    cuenta_corriente.imprimir()

# Programa principal
def main():
    print("🎯" * 25)
    print("     SISTEMA BANCARIO - HERENCIA")
    print("🎯" * 25)
    
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Gestionar Cuenta de Ahorros")
        print("2. Gestionar Cuenta Corriente")
        print("3. Salir")
        
        opcion = obtener_opcion("Seleccione una opción (1-3): ", 1, 3)
        
        if opcion == 1:
            main_cuenta_ahorros()
        elif opcion == 2:
            main_cuenta_corriente()
        elif opcion == 3:
            print("\n¡Gracias por usar el Sistema Bancario! 👋")
            break
        
        if opcion != 3:
            continuar = input("\n¿Desea realizar otra operación? (s/n): ").lower()
            if continuar != 's':
                print("\n¡Gracias por usar el Sistema Bancario! 👋")
                break

# Ejecutar el programa
if __name__ == "__main__":
    main()