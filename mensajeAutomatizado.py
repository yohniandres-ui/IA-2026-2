from datetime import date


fechaHoy = date.today()
usuario = "Usuario sin nombre"

while True:
    print("Menu de opciones")
    print("1.Ingresa tu Nombre")
    print("2.Suma dos Numeros")
    print("3.Quieres saber la fecha de hoy?")
    print("4.Salir")
    opcion = int(input("eliga una opcion"))
    if opcion ==1:
        usuario = input("ingresa tu nombre")
        print("Hola ",usuario,"bienvenido")
    elif opcion ==2:
        numero1 = float(input("Ingreso el primer numero"))
        numero2 = float(input("Ingreso el segundo numero"))
        resultado = numero1 + numero2
        print(usuario,"el resultado es ",resultado)               
    elif opcion ==3:
        print(usuario,"La fecha es:",fechaHoy)
    elif opcion ==4:
        break
    else:
        print("Oye elige una opcion valida")