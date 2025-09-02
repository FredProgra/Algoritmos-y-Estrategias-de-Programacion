
def mostrar_divisores(n):
    print(f"Divisores de {n}:")
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")
    print()

# Programa principal
def ejercicio1():
    n = int(input("Ingrese un número mayor que 0: "))
    if n > 0:mostrar_divisores(n)
    else:print("El número debe ser mayor que 0.")





def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Programa principal
def ejercicio2():
    n = int(input("Ingrese un número mayor que 0: "))
    if es_primo(n): print(f"{n} es un número primo.")
    else:print(f"{n} NO es un número primo.")


def ingresar_lista(n):
    lista = []
    for i in range(n):
        valor = int(input(f"Ingrese el valor {i+1}: "))
        lista.append(valor)
    return lista

def mostrar_lista_y_mayor(lista):
    print("Lista ingresada:", lista)
    print("El mayor valor es:", max(lista))

# Programa principal
def ejercicio3():
    n = int(input("Ingrese la cantidad de elementos (n>0): "))
    if n > 0:
        lista = ingresar_lista(n)
        mostrar_lista_y_mayor(lista)
    else: print("La cantidad debe ser mayor que 0.")


def generar_lista(n):
    return list(range(1, n + 1))

# Programa principal
def ejercicio4():
    n = int(input("Ingrese un número mayor que 0: "))
    if n > 0:
        lista = generar_lista(n)
        print("Lista generada:", lista)
    else:print("El número debe ser mayor que 0.")


print("    Laboratorio 02: Listas en Python")

print("------------------------Menu--------------------\n")
print("\n")
print("EJERCICIOS")
print("1.Elaborar un programa en Python que muestre los divisores de un número (n>0)ingresado por teclado")
print("2.Elaborar un programa que permite determinar si un número es primo o no")
print("3.Elaborar un programa que permita ingresar “n” elementos en una lista (n>0), mostrar lalista y el mayor de todos ellos")

print("4.Escribir un programa en Python que solicite la carga de un valor “n” (n>0),almacene en una lista todos los números desde 1 hasta el valor ingresado, yfinalmente muestre la lista.")

while True:
    option=int(input("Eliga uno de los ejercicios : "))
    if(0<option and option<5):break

if(option==1):ejercicio1()
if(option==2):ejercicio2()
if(option==3):ejercicio3()
if(option==4):ejercicio4()
