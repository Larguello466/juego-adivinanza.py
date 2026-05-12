import random

numero_secreto = random.randint(1, 100)
max_intentos = 5

print("Adivina el número entre 1 y 100")
print(f"Tienes {max_intentos} intentos")

for intento_actual in range(1, max_intentos + 1): #Range no incluye el ultimo numero dentro del parentesis

    intento = int(input(f"Intento {intento_actual}: "))

    if intento == numero_secreto:
        print("¡Ganaste!")
        break

    elif intento < numero_secreto:
        print("El número es más grande")

    else:
        print("El número es más chico")

else:
    # Este else pertenece al for
    # Se ejecuta solo si NO hubo break
    print(f"Perdiste. El número era {numero_secreto}")





