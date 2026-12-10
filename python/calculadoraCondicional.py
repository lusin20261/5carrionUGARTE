print("Bienvenido a la calculadora de edu Ugarte")
while True:
    print("")
    print("¿Que operacion quieres aser?")
    print("1.SUMA")
    print("2.RESTA")
    print("3.MULTIPLICACIÓN")
    print("4.DIVISIÓN")
    print("5.POTENCIA")
    print("6.RADICACIÓN")
    print("7.SALIR")

    opcion = input ("Elige una opcion")

    if (opcion == "1"):
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1+num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:") 
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)
    elif opcion == "3":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la multiplicación es:",num1*num2)
    elif opcion == "4":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero:")
        num2 = int (num2)
        print("El resultado de la divición es:",num1/num2)
    elif opcion == "5":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la potencia es:",num1**num2)
    elif opcion == "6":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la radicación es:",num1**(1/num2))
    elif opcion == "7":
        print("Gracias por usar mi calculadora")
        break
    else:
        print("Opcion incorrecta.intenta nuevamente")
print("HASTA PRONTO XD")
             

        