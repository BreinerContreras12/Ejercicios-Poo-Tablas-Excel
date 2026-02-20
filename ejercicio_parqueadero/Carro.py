
class Carro:

    def __init__(self,placa,tipo_carro,color):
        self.placa = placa
        self.tipo_carro = tipo_carro
        self.color = color

    def get_placa_carro(self):
        return self.placa
    
    def set_placa_carro(self,nueva_placa):
        self.placa = nueva_placa

    def get_tipo_carro(self):
        return self.tipo_carro
    
    def set_tipo_carro(self,nuevo_tipo):
        self.tipo_carro = nuevo_tipo

    def get_color_carro(self):
        return self.color
    
    def set_color_carro(self,nuevo_color):
        self.color = nuevo_color

    def mostrar_info_carro(self):
        print(f"La placa del carro es: {self.placa}\nTipo: {self.tipo_carro}\nColor: {self.color}")