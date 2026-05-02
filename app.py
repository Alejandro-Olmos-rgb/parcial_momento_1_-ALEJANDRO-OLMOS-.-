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
                calcular_nomina()
            elif opcion == 3:
                print(d1)
            elif opcion > 4:
                print("La opcion elegida no existe reintente nuevamente")
        except ValueError: 
            print("El dato ingresado es incorrecto, intente nuevamente")

def registrar_empleado():
    while True:
        try:
            print("-----MENU DE REGISTRO-----\n")
            opc = int(input(
                "1. REALIZAR REGISTRO NUEVO\n"
                "2. IR AL MENU PRINCIPAL\n"
            ))

            if opc == 1:
                print("---BIENVENIDO---\n")

                nombre = input("Ingrese el nombre del empleado: ").lower()
                salario = int(input("Ingrese el salario del trabajador: "))

                d1[nombre] = salario

            elif opc == 2:
                break

            else:
                print("Opción inválida")

        except ValueError:
            print("ERROR, DATO INGRESADO INCORRECTO\n")

def calcular_nomina():

    Aux_Transporte = 160000
    descuento = 0.08

    print("-----CALCULO DE NOMINA-----\n")

    if not d1:
        print("No hay empleados registrados")
        return

    for nombre_Empleado, nomina in d1.items():

        print(f"\nEMPLEADO: {nombre_Empleado}")
        print(f"Salario base: ${nomina}")

        descuentoSalud = nomina * descuento

        if nomina >= 2600000:
            total = nomina - descuentoSalud

            print("NO cuenta con auxilio de transporte")
            print(f"Descuento (8%): ${descuentoSalud}")
            print(f"Salario final: ${total}")

        else:
            transporte = nomina + Aux_Transporte
            total = transporte - descuentoSalud

            print("SI cuenta con auxilio de transporte")
            print(f"Auxilio: ${Aux_Transporte}")
            print(f"Salario con auxilio: ${transporte}")
            print(f"Descuento (8%): ${descuentoSalud}")
            print(f"Salario final: ${total}")

    print("\n----FIN DEL CALCULO----")
    


if __name__ == "__main__":
    try:
        menu_Principal()
    except KeyboardInterrupt:
        print("PROGRAMA FINALIZADO POR EL USUARIO.\n" \
        "NOS VEMOS PRONTO")