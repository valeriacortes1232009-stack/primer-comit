print(hello)
# este programa tiene como funcion principal un menu en el cual hay varios submenus uno de ellos es de operaciones, mensajes y salir
op = 0

while op != 3:
    print("1. Operaciones")
    print("2. Mensajes")
    print("3. Salir")
    op = int(input("Opcion: "))

    if op == 1:
        sub = 0
        while sub != 4:
            print("1. Sumar")
            print("2. Restar")
            print("3. Tabla")
            print("4. Volver")
            sub = int(input("Opcion: "))

            if sub == 1:
                a = int(input("Numero 1: "))
                b = int(input("Numero 2: "))
                print(a + b)

            elif sub == 2:
                a = int(input("Numero 1: "))
                b = int(input("Numero 2: "))
                print(a - b)

            elif sub == 3:
                n = int(input("Numero: "))
                i = int(input("Inicio: "))
                f = int(input("Final: "))

                if i > f:
                    print("error")
                else:
                    for x in range(i, f+1):
                        print(n, "x", x, "=", n*x)

            elif sub != 4:
                print("opcion mala")

    elif op == 2:
        sub = 0
        while sub != 4:
            print("1. Hola")
            print("2. Nombre")
            print("3. Mensaje")
            print("4. Volver")
            sub = int(input("Opcion: "))

            if sub == 1:
                print("Hola mundo")

            elif sub == 2:
                nombre = input("Nombre: ")
                print(nombre)

            elif sub == 3:
                m = input("Mensaje: ")
                print(m)

            elif sub != 4:
                print("opcion mala")

    elif op == 3:
        print("fin")

    else:
        print("opcion mala")