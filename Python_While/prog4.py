#Programa 4
#Moises Guijarro Sanchez
respuesta="x"
while (respuesta!="N") or (respuesta!="n"):
    num=float(input("Ingresa un numero"))
    dob=num*2
    print("El doble es",dob)
    respuesta=input("Deseas continuar [S] [N]?")
    if (respuesta=="N") or (respuesta=="n"):
        break