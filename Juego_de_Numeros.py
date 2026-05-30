import random

def jugar():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    print("¡Bienvenido al juego de Adivina el Número!")
    print("Estoy pensando en un número entre 1 y 100. ¿Puedes adivinarlo?")

    while True:
        try:
            intento = int(input("Introduce tu número: "))
            intentos += 1

            if intento < numero_secreto:
                print("Demasiado bajo. ¡Intenta otra vez!")
            elif intento > numero_secreto:
                print("Demasiado alto. ¡Intenta otra vez!")
            else:
                print(f"¡Felicidades! Adivinaste el número en {intentos} intentos.")
                break
        except ValueError:
            print("Por favor, introduce un número válido.")

if __name__ == "__main__":
    jugar()
    