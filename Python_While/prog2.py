#Programa 2
#Moises Guijarro Sanchez
respuesta="x"
while (respuesta!="N") or (respuesta!="n"):
    ciudad=input("Introduce ciudad")
    print("La ciudad es",ciudad)
    respuesta=input("Deseas continuar [S] [N]?")
    if (respuesta=="N") or (respuesta=="n"):
        break