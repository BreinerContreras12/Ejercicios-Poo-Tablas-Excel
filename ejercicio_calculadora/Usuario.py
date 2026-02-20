
class Usuario:
    def __init__(self,cedula,nombre):
        self.cedula = cedula
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre
    
    def set_nombre(self,nuevo_nombre):
        self.nombre = nuevo_nombre

    def get_cedula(self):
        return self.cedula
    
    def set_cedula(self,nueva_cedula):
        self.cedula = nueva_cedula

    def mostrar_info(self):
        print(f"Nombre: {self.nombre} \n Cedula: {self.cedula}")
        
        