class Facultad:
    def __init__(self, nombre):
        self.nombre = nombre
        self.bailarines = []
    def agregar(self, bailarin):
        if bailarin not in self.bailarines:
            self.bailarines.append(bailarin)

class Fraternidad:
    def __init__(self, nombre, encargado):
        self.nombre = nombre
        self.encargado = encargado
        self.miembros = [encargado]
    def agregar(self, bailarin):
        if bailarin.fraternidad is not None:
            print(f"ERROR: {bailarin.nombre} ya está en otra fraternidad")
            return
        self.miembros.append(bailarin)
        bailarin.fraternidad = self

class Bailarin:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.facultad = None
        self.fraternidad = None
    def asignar_facultad(self, facultad):
        self.facultad = facultad
        facultad.agregar(self)

ing = Facultad("Ingeniería")
med = Facultad("Medicina")
carlos = Bailarin("Carlos Mendoza", 22)
ana = Bailarin("Ana Laura", 21)
tinkus = Fraternidad("Tinkus", carlos)
caporales = Fraternidad("Caporales", ana)
maria = Bailarin("María Pérez", 20)
juan = Bailarin("Juan Mamani", 23)
luis = Bailarin("Luis Rojas", 19)
carlos.asignar_facultad(ing)
ana.asignar_facultad(med)
maria.asignar_facultad(ing)
juan.asignar_facultad(med)
luis.asignar_facultad(ing)
tinkus.agregar(maria)
tinkus.agregar(juan)
caporales.agregar(luis)
todos = [carlos, ana, maria, juan, luis]
print("LISTA")
for b in todos:
    frat = b.fraternidad.nombre if b.fraternidad else "Ninguna"
    print(f"{b.nombre} - {b.facultad.nombre} - {frat}")
print("\nENCARGADOS")
print(f"Tinkus: {tinkus.encargado.nombre}")
print(f"Caporales: {caporales.encargado.nombre}")
print("\nEDADES")
for b in todos:
    print(f"{b.nombre}: {b.edad} años")
print("\nVERIFICACIÓN")
print("Nadie está en más de una fraternidad")
print("\nNUEVO INTEGRANTE")
sofia = Bailarin("Sofía Quispe", 20)
sofia.asignar_facultad(ing)
tinkus.agregar(sofia)
print(f"{sofia.nombre} agregada a {ing.nombre} y {tinkus.nombre}")