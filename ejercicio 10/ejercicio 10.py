class Persona:
    def __init__(self, nombre, apellido, edad, ci):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.ci = ci

class Speaker(Persona):
    def __init__(self, nombre, apellido, edad, ci, especialidad):
        super().__init__(nombre, apellido, edad, ci)
        self.especialidad = especialidad

class Participante(Persona):
    def __init__(self, nombre, apellido, edad, ci, nroTicket):
        super().__init__(nombre, apellido, edad, ci)
        self.nroTicket = nroTicket

class Charla:
    def __init__(self, nombreCharla, lugar, speaker):
        self.nombreCharla = nombreCharla
        self.lugar = lugar
        self.speaker = speaker
        self.participantes = []
        self.np = 0
    def agregar(self, p):
        if len(self.participantes) < 50:
            self.participantes.append(p)
            self.np += 1

class Evento:
    def __init__(self, nombre):
        self.nombre = nombre
        self.charlas = []
    def agregar(self, charla):
        self.charlas.append(charla)
    def edadPromedio(self):
        total = 0
        cant = 0
        visto = set()
        for c in self.charlas:
            for p in c.participantes:
                if p.ci not in visto:
                    visto.add(p.ci)
                    total += p.edad
                    cant += 1
        if cant == 0:
            return 0
        return total / cant
    def buscar(self, nombre, apellido):
        encontrado = False
        for c in self.charlas:
            if c.speaker.nombre == nombre and c.speaker.apellido == apellido:
                print(f"Sí - Speaker en {c.nombreCharla}")
                encontrado = True
            for p in c.participantes:
                if p.nombre == nombre and p.apellido == apellido:
                    print(f"Sí - Participante en {c.nombreCharla}")
                    encontrado = True
        if not encontrado:
            print("No")
    def eliminarSpeaker(self, ci):
        self.charlas = [c for c in self.charlas if c.speaker.ci != ci]
    def ordenar(self):
        self.charlas.sort(key=lambda c: c.np, reverse=True)
        print("Charlas ordenadas por número de participantes:")
        for c in self.charlas:
            print(c.nombreCharla, "-", c.np, "participantes")

e = Evento("Congreso Tech 2025")
s1 = Speaker("Juan", "Pérez", 35, 1001, "IA")
s2 = Speaker("Ana", "Gómez", 40, 1002, "Redes")
p1 = Participante("María", "López", 25, 2001, 10)
p2 = Participante("Pedro", "Silva", 30, 2002, 11)
p3 = Participante("Luis", "Torres", 28, 2003, 12)
p4 = Participante("Sofía", "Ruiz", 32, 2004, 13)
c1 = Charla("Intro IA", "Sala1", s1)
c1.agregar(p1); c1.agregar(p2); c1.agregar(p3)
c2 = Charla("Redes", "Sala2", s2)
c2.agregar(p1); c2.agregar(p4)
c3 = Charla("Machine Learning", "Sala1", s1)
c3.agregar(p2); c3.agregar(p3); c3.agregar(p4)
e.agregar(c1)
e.agregar(c2)
e.agregar(c3)
print("a) Edad promedio participantes:", e.edadPromedio())
print("\nb) Búsquedas")
e.buscar("Juan", "Pérez")
e.buscar("María", "López")
e.buscar("Carlos", "Nadie")
print("\nc) Eliminar speaker con CI 1001")
e.eliminarSpeaker(1001)
for c in e.charlas:
    print("Quedó:", c.nombreCharla)
print("\nd) Ordenar charlas")
e.ordenar()