from Clases.personas import persona

class Profesor(persona):
    def __init__(self):
        self.clave = ""
        

    def leerDatosProfesor(self):
        self.clave = input("Ingrese la clave: ")
        

    def mostrarDatosProfesor(self):
        print(self.clave)