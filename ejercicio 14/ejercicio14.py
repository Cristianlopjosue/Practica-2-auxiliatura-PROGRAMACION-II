class Empleado:
    def __init__(self, nombre, puesto, salario):
        self.nombre = nombre
        self.puesto = puesto
        self.salario = salario

    def __str__(self):
        return f"{self.nombre} - {self.puesto} - Salario: {self.salario}"


class Empresa:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []
    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
    def mostrar_informacion(self):
        print(f"Empresa: {self.nombre}")
        print("Empleados:")
        if not self.empleados:
            print("  Ninguno")
        else:
            for e in self.empleados:
                print("  " + str(e))
    def buscar_por_nombre(self, nombre):
        for e in self.empleados:
            if e.nombre.lower() == nombre.lower():
                print("Empleado encontrado:")
                print("  " + str(e))
                return e
        print("Empleado no encontrado")
        return None
    def eliminar_por_nombre(self, nombre):
        for i, e in enumerate(self.empleados):
            if e.nombre.lower() == nombre.lower():
                self.empleados.pop(i)
                print(f"{nombre} eliminado")
                return
        print("Empleado no encontrado")
    def promedio_salarial(self):
        if not self.empleados:
            print("No hay empleados")
            return 0
        total = sum(e.salario for e in self.empleados)
        promedio = total / len(self.empleados)
        print(f"Promedio salarial: {promedio}")
        return promedio
    def empleados_salario_mayor(self, valor):
        encontrados = [e for e in self.empleados if e.salario > valor]
        if not encontrados:
            print(f"Ningún empleado con salario > {valor}")
        else:
            print(f"Empleados con salario > {valor}:")
            for e in encontrados:
                print("  " + str(e))

empresa = Empresa("Tech Solutions")
empresa.agregar_empleado(Empleado("Juan Pérez", "Desarrollador", 2500))
empresa.agregar_empleado(Empleado("Ana Gómez", "Diseñadora", 2200))
empresa.agregar_empleado(Empleado("Carlos López", "Gerente", 4000))
empresa.agregar_empleado(Empleado("María Ruiz", "Analista", 2800))
print("Información inicial")
empresa.mostrar_informacion()
print("\nBúsqueda")
empresa.buscar_por_nombre("ana gómez")
print("\nPromedio salarial")
empresa.promedio_salarial()
print("\nEmpleados con salario > 2500")
empresa.empleados_salario_mayor(2500)
print("\nEliminar empleado")
empresa.eliminar_por_nombre("Carlos López")
print("\nInformación final")
empresa.mostrar_informacion()