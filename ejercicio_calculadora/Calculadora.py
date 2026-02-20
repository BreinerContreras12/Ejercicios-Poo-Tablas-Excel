
class Calculadora:
    def __init__(self,fecha):
        self.fecha = fecha
        self.resultado = ""
        self.tipo_operacion = ""
        self.texto_tabla = ""

    def get_numero_1(self):
        return self.numero_1
    
    def set_numero_1(self,nuevo_num1):
        self.numero_1 = nuevo_num1

    def get_numero_2(self):
        return self.numero_2
    
    def set_numero_2(self,nuevo_num2):
        self.numero_2 = nuevo_num2

    def get_fecha(self):
        return self.fecha
    
    def set_fecha(self,nueva_fecha):
        self.fecha = nueva_fecha

    def get_resultado(self):
        return self.resultado
    
    def set_resultado(self,nuevo_resultado):
        self.resultado = nuevo_resultado

    def get_tipo_operacion(self):
        return self.tipo_operacion
    
    def set_tipo_operacion(self,tipo_operacion):
        self.tipo_operacion = tipo_operacion
    
    def mostrar_fecha(self):
        print(f"La fecha de ingreso es: {self.fecha}")

    def sumar_numeros(self,numero_1,numero_2):
        return (numero_1 + numero_2)
        
    def restar_numeros(self,numero_1,numero_2):
        return numero_1 - numero_2
        
    def multiplicar_numeros(self,numero_1,numero_2):
        return numero_1*numero_2
        
    def dividir_numeros(self,numero_1,numero_2):
        return numero_1/numero_2
    
    def hacer_operacion(self,numero_1,numero_2,tipo_operacion):

        self.tipo_operacion = tipo_operacion

        numero_1 = numero_1.get_numero()
        numero_2 = numero_2.get_numero()

        if self.tipo_operacion == "suma":
            self.resultado = self.sumar_numeros(numero_1,numero_2)
        elif self.tipo_operacion == "resta":
            self.resultado = self.restar_numeros(numero_1,numero_2)
        elif self.tipo_operacion == "multiplicacion":
            self.resultado = self.multiplicar_numeros(numero_1,numero_2)
        elif self.tipo_operacion == "division":
            self.resultado = self.dividir_numeros(numero_1,numero_2)

    def mostrar_info_calculadora(self):
        print(f"La fecha de ingreso del usuario es: {self.fecha}\nEl resultado es: {self.resultado}\nEl tipo de operacion es: {self.tipo_operacion} ")

    def guardar_datos(self,obj_usuario,obj_numero1,obj_numero2):

        num1 = obj_numero1.get_numero() 
        num2 = obj_numero2.get_numero()
        nombre = obj_usuario.get_nombre()
        cedula = obj_usuario.get_cedula()

        self.texto_tabla += f"Nombre usuario: {nombre}, Cedula usuario: {cedula}, Fecha: {self.fecha}, Numero 1: {num1}, Numero 2: {num2}, Tipo de operacion: {self.tipo_operacion}, Resultado: {self.resultado}\n"

    def mostrar_tabla(self):
        print(self.texto_tabla)