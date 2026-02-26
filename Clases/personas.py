class persona:
    def __init__(self):
        self.nombre = ""
        self.apellidoss = ""
        
    def leerDatosPersona(self):
        self.nombre = input("Ingrese el nombre: ")
        self.apellidoss = input("Ingrese los apellidos: ")

    def mostrarDatosPersona(self):
        print(self.nombre, self.apellidoss)


