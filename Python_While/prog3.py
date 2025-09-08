#Programa 3
#Moises Guijarro Sanchez
num=0
sprom=0
respuesta="x"
while (respuesta!="N") or (respuesta!="n"):
    calif=float(input("Ingrese calificacion"))
    sprom=sprom+calif
    num=num+1
    prom=sprom/num
    respuesta=input("Deseas continuar [S] [N]?")
    if (respuesta=="N") or (respuesta=="n"):
        break
print("El promedio es",prom)