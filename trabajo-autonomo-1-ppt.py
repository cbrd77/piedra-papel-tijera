REGLAS_DEl_JUEGO = """Bienvenido al juego de piedra, papel o tijera.
Elige entre:
piedra
papel
tijera"""

#Esta función muestra las reglas del juego
def mostrar_menu():
    print(REGLAS_DEl_JUEGO)
    
jugar = "s"
#el while permite jugar mientras la respuesta del usuario sea "s" una vez terminado su primer intento
while jugar == "s":
    mostrar_menu()
#el usuario ingresa su elección
    elección_jugador = input("Ingresa tu elección: ")

#se revisa si la jugada es válida, si no lo es se le pide al usuario que ingrese otra jugada
    while elección_jugador not in ["piedra", "papel", "tijera"]:
        print("Elección inválida")
        elección_jugador = input("Ingresa tu elección: ")
    print("Tu elección:", elección_jugador)

#el computador elige una jugada al azar
    import random
    opciones = ["piedra", "papel", "tijera"]
    resultado = random.choice(opciones)
    print("Elección de la computadora:", resultado)

#se comparan las jugadas 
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

#el programa pregunta al usuario si quiere jugar otra vez o no
    jugar = input("¿Quieres jugar otra vez? (s/n): ")
    while jugar not in ["s", "n"]:
        print("Elección inválida")
        jugar = input("¿Quieres jugar otra vez? (s/n): ")

print("Gracias por jugar")

    