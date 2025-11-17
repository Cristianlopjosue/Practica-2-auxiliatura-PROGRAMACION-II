class FondosInsuficientesException(Exception):
    pass

class CuentaBancaria:
    def __init__(self, numeroCuenta, titular, saldo=0.0):
        self.numeroCuenta = numeroCuenta
        self.titular = titular
        self.saldo = saldo
    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto a depositar deve ser positivo")
        self.saldo += monto
    def retirar(self, monto):
        if monto > self.saldo:
            raise FondosInsuficientesException(f"Fondos insuficientes. Saldo: {self.saldo}, retiro solicitado: {monto}")
        self.saldo -= monto
    def mostrarInfo(self):
        print(f"Numero de cuenta: {self.numeroCuenta}")
        print(f"Titular: {self.titular}")
        print(f"Saldo: {self.saldo:.2f}\n")
        
cuenta = CuentaBancaria("12345", "Juan Perez", 1000.0)
print("Cuenta inicial")
cuenta.mostrarInfo()
try:
    cuenta.depositar(500)
    print("Deposido de 500 realisado\n")
    cuenta.mostrarInfo()
except ValueError as e:
    print("Error:", e)
try:
    cuenta.depositar(-200)
except ValueError as e:
    print("Error esperao en deposito negativo:", e, "\n")
try:
    cuenta.retirar(300)
    print("Retiro de 300 realisado\n")
    cuenta.mostrarInfo()
except FondosInsuficientesException as e:
    print("Error:", e)
try:
    cuenta.retirar(2000)
except FondosInsuficientesException as e:
    print("Error esperao en retiro excesivo:", e, "\n")
print("Estado final")
cuenta.mostrarInfo()