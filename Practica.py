
from datetime import date


fechaHoy = date.today()
usuario = "Andres H"

from datetime import datetime
ahora = datetime.now()
print(ahora)


import pytz
from datetime import datetime
zona = pytz.timezone('America/Bogota')
hora_bogota = datetime.now(zona)
print(hora_bogota)

while True:
    print("Menu")
    print("1.Cual es tu Nombre?")
    print("2.Numero de documento Identidad")
    print("3.Direccion de recidencia")
    print("4.Salir")
    opcion = int(input("eliga una opcion"))
    if opcion ==1:
        usuario = input("Andres H")
        print("Hola ",usuario,"bienvenido")
    elif opcion ==2:
        numero1 = float(input("Ingrese el numero de Identidad"))
        print(usuario,"el resultado es ",numero1)               
    elif opcion ==3:
        print("Cl 2 7-93")
    elif opcion ==4:
        break
    else:
        print("Oye elige una opcion valida")