from Numero import Numero
from Usuario import Usuario
from Calculadora import Calculadora


obj_calculadora = Calculadora("18-02-2026")

while True:

    #Simple mensaje de bienvenida
    print(f"Bienvenido a la calculadora Usuario")

    #Se piden los datos basicos al usuario y se almacenan en variables 
    nombre = input("Por favor digite su nombre: ")
    cedula = input("Ahora digite su cedula: ")

    #Se hace la instancia del objeto usuario y se pasan como argumentos las variables cedula y nombre
    obj_usuario = Usuario(cedula,nombre)

    print(f"Hola, {nombre}")

    n1 = int(input("Digite el primer numero: "))
    n2 = int(input("Digite el segundo numero: "))
    obj_numero_1 = Numero(n1)
    obj_numero_2 = Numero(n2)

    op = input("Digite el tipo de operacion que desea realizar: ")

    obj_calculadora.hacer_operacion(obj_numero_1,obj_numero_2,op)
    obj_calculadora.guardar_datos(obj_usuario,obj_numero_1,obj_numero_2)
    obj_calculadora.mostrar_tabla()

    continuar = input("¿Desea continuar? (si/no): ")

    if continuar == "no":
        break



        

    


