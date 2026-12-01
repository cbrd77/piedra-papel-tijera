REGLAS_DEl_JUEGO = """Bienvenido al juego de piedra, papel o tijera.
Elige entre:
piedra
papel
tijera"""

jugar = "s"

while jugar == "s":
    print(REGLAS_DEl_JUEGO)

    elección_jugador = input("Ingresa tu elección: ")

    while elección_jugador not in ["piedra", "papel", "tijera"]:
        print("Elección inválida")
        elección_jugador = input("Ingresa tu elección: ")
    print("Tu elección:", elección_jugador)

    import random
    opciones = ["piedra", "papel", "tijera"]
    resultado = random.choice(opciones)
    print("Elección de la computadora:", resultado)

    if elección_jugador == "piedra" and resultado == "tijera":
        print("Ganaste")
    elif elección_jugador == "piedra" and resultado == "papel":
        print("Perdiste")
    elif elección_jugador == "piedra" and resultado == "piedra":
        print("Empate")

    if elección_jugador == "papel" and resultado == "tijera":
        print("Perdiste")
    elif elección_jugador == "papel" and resultado == "papel":
        print("Empate")
    elif elección_jugador == "papel" and resultado == "piedra":
        print("Ganaste")

    if elección_jugador == "tijera" and resultado == "piedra":
        print("Perdiste")
    elif elección_jugador == "tijera" and resultado == "papel":
        print("Ganaste")
    elif elección_jugador == "tijera" and resultado == "tijera":
        print("Empate")

    jugar = input("¿Quieres jugar otra vez? (s/n): ")
    while jugar not in ["s", "n"]:
        print("Elección inválida")
        jugar = input("¿Quieres jugar otra vez? (s/n): ")

print("Gracias por jugar")

    