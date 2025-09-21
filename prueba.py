## prueba.py
import random

def juego_adivinanza():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    print("🎯 Adivina el número secreto entre 1 y 100")

    while True:
        intento = int(input("Tu intento: "))
        intentos += 1

        if intento < numero_secreto:
            print("El número secreto es más grande 📈")
        elif intento > numero_secreto:
            print("El número secreto es más pequeño 📉")
        else:
            print(f"🎉 ¡Correcto! El número era {numero_secreto}. Lo lograste en {intentos} intentos.")
            break

juego_adivinanza()
