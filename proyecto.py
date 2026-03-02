import random

random.randint(1, 20)

numero_secreto =random.randint(1,20)

usuario = 0

while usuario != numero_secreto:

    usuario = int(input("ingresá un numero: "))

    if numero_secreto == usuario:
        print("buena! ,lo lograste")

    elif numero_secreto < usuario:
        print("casí, es un poco más chico")

    else:
        print("es un poco más grande")

 

