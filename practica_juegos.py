from random import random

def adivinar_numero():
    MIN = 1
    MAX = 100
    numero_intentos = 1
    maximo_intentos = int(input("insertar numero de intentos: "))
    numero_adivinar = int(random()*(MAX - MIN) + MIN)
    while numero_intentos < maximo_intentos:
        numero_ingresado = int(input("insertar número: "))
        if numero_ingresado < numero_adivinar:
            print("El número es mayor")
        elif numero_ingresado > numero_adivinar:
            print("El número es menor")
        else:
            print("Felicidades! has adivinado el numero en", numero_intentos, "intentos.")
        numero_intentos +=1
        if numero_intentos==maximo_intentos:
            print("Lo siento! has agotado tus intentos, el numero era:", numero_adivinar)

print("Bienvenido al juego de adivinar el numero!")
