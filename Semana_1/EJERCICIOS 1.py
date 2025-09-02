print("Menu")
print("")
nummero1=int(input("Inrese el mumero 1\n"))
nummero2=int(input("Inrese el mumero 2\n"))
nummero3=int(input("Inrese el mumero 3\n"))
nummero4=int(input("Inrese el mumero 4\n"))

mayor=nummero1
if(mayor<nummero2): mayor=nummero2

if(mayor<nummero3): mayor=nummero3


print("f{El numero mayor es+fmayor}",mayor)
def Numero_Mayor():
    nummero1=int(input("Inrese el mumero 1\n"))
    nummero2=int(input("Inrese el mumero 2\n"))
    nummero3=int(input("Inrese el mumero 3\n"))
    nummero4=int(input("Inrese el mumero 4\n"))
    mayor=nummero2
    if(nummero2>mayor): mayor=nummero1
    elif(nummero3>mayor): mayor=nummero3
    else: mayor=nummero4
    print("f{El numero mayor es+fmayor}",mayor)

print("Usando el Metodo")
Numero_Mayor()