def CalcularNumeroMayor():
    num1=int(input("Ingresar Primer Numero:\n"))
    num2=int(input("Ingresar Segundo Numero:\n"))
    num3=int(input("Ingresar Tercer Numero:\n"))
    mayor=num1
    if(num1>=mayor) :mayor=num1
    if(num2>=mayor) : mayor=num2
    if(num3>=mayor): mayor=num3
    print("El numero mayor con la funcion  es : ",mayor)
def VerificarNumero():
    num1=int(input("Escribir un numero"))
    if(num1>0):print("numero positivo")
    elif(num1<0):print("numero negatico")
    else :print("Numero es cero")

def MostrarCantidadDigitos():
    num=int(input("Ingresar un número entre 0 y 999 : "))
    if(num<10):print(f"El numero{num} tiene un digito")
    elif(num<100):print(f"El numero {num} tiene 2 digitos")
    elif(num<1000):print(f"El numero {num} tiene 3 digitos")
    else: print(f"El numero {num} tiene mas de 3 digitos")
    

def MostrarCantidadDigitosConValidacion():
    while True:
        num=int(input("Ingresar un número entre 0 y 999 : "))
        if(num>=0 and num<1000):break
    if(num<10):print(f"El numero{num} tiene un digito")
    elif(num<100):print(f"El numero {num} tiene 2 digitos")
    elif(num<1000):print(f"El numero {num} tiene 3 digitos")
       
    






print("    Laboratorio 01: Introducción a Python")

print("------------------------Menu--------------------\n")
print("\n")
print("EJERCICIOS")
print("1.Ingresar 3 números enteros distintos y mostrar el mayor")
print("2.Ingresar un número y mostrar si es negativo, positivo o cero")
print("3.Ingresar un número entre 0 y 999, luego mostrar la cantidad de dígitos que tiene ")
print("{sin validaciones en el ingreso del numero}")
print("4.Ingresar un número entre 0 y 999, luego mostrar la cantidad de dígitos que tiene. Utilizar un do-while para garantizarque el dato ingresado esté en el rango permitido")

while True:
    option=int(input("Eliga uno de los ejercicios : "))
    if(0<option and option<5):break

if(option==1):CalcularNumeroMayor()
if(option==2):VerificarNumero()
if(option==3):MostrarCantidadDigitos()
if(option==4):MostrarCantidadDigitosConValidacion()


