from Clases.personas import persona

class Alumno(persona):
    def __init__(self):
        self.cuenta = ""

    def leerDatosAlumno(self):
        self.cuenta = input("Ingrese la cuenta: ")

    def mostrarDatosAlumno(self):
        print(self.cuenta)