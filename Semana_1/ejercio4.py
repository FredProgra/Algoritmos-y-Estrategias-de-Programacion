def longitud():

    n = int(input("Ingrese un Numero del 0 al 999: "))

    

    while (n>999 or n<0):

        n = int(input("Ingrese un Numero valido de 0 al 999: "))



    m = len(str(n))

    print("La longitud del numero ingresado es: ",m)



longitud()