import random

NUMERO_SECRETO = random.randint(1,50)
cont = 0 #contador
control = True
intentos_max =  5 #esto es optativo

print(NUMERO_SECRETO)

print(f"""
      {"#"*40}
                Bienvenidos !
        Vamos a Jugar a ADINVA EL NUMERO
      {"#"*40}\n""")


while control and cont < intentos_max:
    n = input("Ingrese un numero entre 1 y 50: ")

    if n.isdigit():
        n = int(n)
        
        if n >= 1 and n <= 50:
            cont+=1 #es opcional ponerlo aca o dentro de cada intento
            if n > NUMERO_SECRETO:
                print("El numero secreto es MENOR")
                #cont+=1
            elif n < NUMERO_SECRETO:
                print("El numero secreto es MAYOR")
                #cont+=1
            else:
                print("Felicidades adivinaste el numero")
                control = False
        else:
            print("El numero ingresado esta fuera de rango")
    else:
        print("En este juego solo se aceptan numeros enteros positivos")

if cont == intentos_max and control: #ajustar la condicion dependiendo donde este el cont
    print(f"Perdistes... el numero secreto era... {NUMERO_SECRETO}")