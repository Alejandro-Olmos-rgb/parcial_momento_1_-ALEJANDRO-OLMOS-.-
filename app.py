# "SISTEMA DE NONIMA PARA STARTUP"

d1 = {}

def menu_Principal():
    while(True):
        try:
            print("-----BIENVENIDO AL SISTEMA DE NOMINA STARTUP-----\n")
            print("¿Que deseas realizar hoy?")
            opcion = int(input("Opcion 1: REGISTRAR EMPLEADO\n" \
            "Opcion 2: CALCULAR NOMINA\n" \
            "Opcion 3: VER LISTA DE EMPLEADOS Y SALARIOS\n"
            "Opcion 4: SALIR\n"))

            if opcion == 4:
                print("-----GRACIAS POR UTILIZAR NUESTROS SERVICIOS-----\n")
                break
            elif opcion == 1:
                 registrar_empleado()
            elif opcion == 2:
                pass
            elif opcion == 3:
                print(d1)
            elif opcion == 4:
                pass
            elif opcion > 4:
                print("La opcion elegida no existe reintente nuevamente")
        except ValueError: 
            print("El dato ingresado es incorrecto, intente nuevamente")

def registrar_empleado():
    while(True):
        try:
            print("-----MENU DE REGISTRO-----\n")
            opc = int(input("Opcion 1: REALIZAR REGISTRO NUEVO\n" \
            "Opcion 2: IR AL MENU PRINCIPAL\n"))
        except ValueError:
            print("ERROR, DATO INGRESADO INCORRECTO REINTENTE NUEVAMENTE\n")
            
        if opc == 1:
            while(True):
                try:
                    print("---BIENVENIDO---\n")
                    clave = input("Ingrese la clave que es: -- nombre --\n").lower()
                    valor = input("Ingrese el Nombre del empleado: (Primer nombre y apellido)\n").lower()
                    d1[clave] = valor
                    clave_2 = input("Ingrese la clave que es: -- salario --\n")
                    valor_2 = int(input("Ingrese el salario del Trabajador: (Sin puntos ni comas) \n"))
                    d1[clave_2] = valor_2
                    registrar_empleado()
                except ValueError:
                    print("ERROR, DATO INGRESADO INCORRECTO, REINTENTE NUEVAMENTE")
        elif opc == 2:
            menu_Principal()
                    

if __name__ == "__main__":
    menu_Principal()
