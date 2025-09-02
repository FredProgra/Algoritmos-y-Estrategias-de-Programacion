

print("----------------------------------------------------\n")
print("        CALCULAR EL NUMERO MAYOR DIGITADO\n")
num1=int(input("Ingresar Primer Numero:\n"))
num2=int(input("Ingresar Segundo Numero:\n"))
num3=int(input("Ingresar Tercer Numero:\n"))
mayor=num1
if(num1>=mayor) :mayor=num1
if(num2>=mayor) : mayor=num2
if(num3>=mayor): mayor=num3

print("El numero mayor es :",mayor)


#Con Funcion

def CalculoDelNumeroMayor():
    
    mayor=num1
    if(num1>=mayor) :mayor=num1
    if(num2>=mayor) : mayor=num2
    if(num3>=mayor): mayor=num3
    print("El numero mayor con la funcion  es :",mayor)


CalculoDelNumeroMayor()

    
