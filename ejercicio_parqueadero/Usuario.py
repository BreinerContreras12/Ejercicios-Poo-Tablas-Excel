
class Usuario:

    def __init__(self,cedula,nombre,tipo_usuario):
        self.cedula = cedula
        self.nombre = nombre
        self.tipo_usuario = tipo_usuario

    def get_cedula_usuario(self):
        return self.cedula
    
    def set_cedula_usuario(self,nueva_cedula):
        self.cedula = nueva_cedula

    def get_nombre_usuario(self):
        return self.nombre
    
    def set_nombre_usuario(self,nuevo_nombre):
        self.nombre = nuevo_nombre

    def get_tipo_usuario(self):
        return self.tipo_usuario
    
    def set_tipo_usuario(self,nuevo_tipo):
        self.tipo_usuario = nuevo_tipo

    def mostrar_info_usuario(self):
        print(f"El nombre del usuario es: {self.nombre}\nSu id es: {self.cedula}\nEs de tipo: {self.tipo_usuario}")
