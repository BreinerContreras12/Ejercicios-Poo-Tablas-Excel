from datetime import datetime

class Parqueadero:

    def __init__(self,estado,puesto):
        self.fecha_entrada = ""
        self.hora_entrada = ""
        self.hora_salida = ""
        self.estado = estado
        self.puesto = puesto
        self.texto_tabla = ""

    def get_fecha_entrada(self):
        return self.fecha_entrada
    
    def set_fecha_entrada(self,fecha_entrada):
        self.fecha_entrada = fecha_entrada

    def get_hora_entrada(self):
        return self.hora_entrada
    
    def set_hora_entrada(self,hora_entrada):
        self.hora_entrada = hora_entrada

    def get_hora_salida(self):
        return self.hora_salida
    
    def set_hora_salida(self,hora_salida):
        self.hora_salida = hora_salida

    def get_estado(self):
        return self.estado
    
    def set_estado(self,nuevo_estado):
        self.estado = nuevo_estado

    def get_puesto(self):
        return self.puesto
    
    def set_puesto(self,nuevo_puesto):
        self.puesto = nuevo_puesto

    def get_texto_tabla(self):
        return self.texto_tabla
    
    def set_texto_habla(self,texto_tabla):
        self.texto_tabla = texto_tabla

    def registrar_entrada(self,obj_usuario,obj_carro):
        
        nombre = obj_usuario.get_nombre_usuario()
        cedula = obj_usuario.get_cedula_usuario()
        tipo = obj_usuario.get_tipo_usuario()
        placa = obj_carro.get_placa_carro()
        tipo_carro = obj_carro.get_tipo_carro()
        color = obj_carro.get_color_carro()

        ahora = datetime.now()
        fecha = ahora.strftime("%Y-%m-%d")
        hora_entrada = ahora.strftime("%H:%M:%S")

        self.texto_tabla += f" ---- ENTRADA ---- \nNombre usuario: {nombre}, Cedula usuario: {cedula}, Tipo de usuario: {tipo}\nPlaca carro: {placa}, Tipo carro: {tipo_carro}, Color carro: {color}\nFecha entrada: {fecha}, Hora entrada: {hora_entrada}, Puesto: {self.puesto}, Estado: {self.estado}\n"

    def registrar_salida(self,obj_usuario,obj_carro):
        
        nombre = obj_usuario.get_nombre_usuario()
        cedula = obj_usuario.get_cedula_usuario()
        tipo = obj_usuario.get_tipo_usuario()
        placa = obj_carro.get_placa_carro()
        tipo_carro = obj_carro.get_tipo_carro()
        color = obj_carro.get_color_carro()

        ahora = datetime.now()
        fecha = ahora.strftime("%Y-%m-%d")
        hora_salida = ahora.strftime("%H:%M:%S")

        self.texto_tabla += f" ---- SALIDA ---- \nNombre usuario: {nombre}, Cedula usuario: {cedula}, Tipo de usuario: {tipo}\nPlaca carro: {placa}, Tipo carro: {tipo_carro}, Color carro: {color}\nFecha entrada: {fecha}, Hora salida: {hora_salida}, Puesto: {self.puesto}, Estado: {self.estado}\n"

    def mostrar_tabla(self):
        print(self.texto_tabla)