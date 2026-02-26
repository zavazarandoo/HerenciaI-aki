from Clases.profesoress import Profesor
from Clases.alumnos import Alumno
    
class Exalumnos(Profesor, Alumno):
    def __init__(self):
        super().__init__()
        self.titulo = ""
        
    def leerDatosExalumno(self):
       self.titulo = input("Ingrese el titulo: ")
    
    def mostrarDatosExalumno(self):
        self.titulo = input("Ingrese el titulo: ")
        print(self.titulo)
        