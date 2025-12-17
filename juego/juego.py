import random

hp_jugador = 15
hp_monstruo = 15

print("⚔️ Arena Python")
print("1) Atacar  2) Curar")

while hp_jugador > 0 and hp_monstruo > 0:
    print("\nTu HP:", hp_jugador, "| Monstruo:", hp_monstruo)
    accion = input("Acción: ")

    if accion == "1":
        dano = random.randint(4, 10)
        hp_monstruo -= dano
        print("Pegas y haces", dano)

    elif accion == "2":
        cura = random.randint(3, 8)
        hp_jugador += cura
        print("Te curas", cura)

    else:
        print("Eso no vale")

    if hp_monstruo <= 0:
        break

    # Turno del monstruo    
    dano_m = random.randint(3, 9)
    hp_jugador -= dano_m
    print("El monstruo te pega", dano_m)

if hp_jugador > 0:
    print("🏆 GANAS")
else:
    print("💀 PIERDES")