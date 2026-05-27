def (self)
    MIN = 1
    MAX = 100
    numero_intentos = 1
    maximo_intentos = int(input("insertar numero de intentos: "))
    numero_adivinar = ramdom.randint(MIN, MAX)
    while numero_intentos < maximo_intentos :
        numero_adivinar = ramdom.randint(MIN, MAX)
        numero_ingresado = int(input("insertar numero"))
