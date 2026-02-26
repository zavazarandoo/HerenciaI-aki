from Clases.alumnos import Alumno
from Clases.profesoress import Profesor
from Clases.exalumnoss import Exalumnos

def main():
    #al = Alumno()
    #al.leerDatosPersona()
    #al.leerDatosAlumno()
    #al.mostrarDatosPersona()
   # al.mostrarDatosAlumno()

   # prof = Profesor()
   # prof.leerDatosPersona()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()

    exa = Exalumnos()
    exa.leerDatosPersona()
    exa.leerDatosProfesor()
    exa.leerDatosAlumno()
    exa.leerDatosExalumno()
    print("********")
    exa.mostrarDatosPersona()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosAlumno()
    exa.mostrarDatosExalumno()

if __name__ == "__main__":
    main()
