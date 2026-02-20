from Carro import Carro
from Usuario import Usuario
from Parqueadero import Parqueadero

obj_carro_1 = Carro("CDU47H","SEDAN","GRIS")
#obj_carro_1.mostrar_info_carro()

obj_usuario_1 = Usuario("1094053018","camilo","admin")
#obj_usuario_1.mostrar_info_usuario()

print("Bienvenido al parqueadero usuario")
obj_parqueadero = Parqueadero("Ocupado","F-32")
obj_parqueadero.registrar_entrada(obj_usuario_1,obj_carro_1)
obj_parqueadero.registrar_salida(obj_usuario_1,obj_carro_1)
#salir = input(f"{obj_usuario_1.get_nombre_usuario()}, ¿Desea salir del parqueadero? (si/no): ")
#if salir == "si":
obj_parqueadero.mostrar_tabla()

