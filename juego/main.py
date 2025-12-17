import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Configuración de la ventana
ANCHO = 800
ALTO = 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Arena Python - Combate")

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)
GRIS = (100, 100, 100)

# Fuentes
fuente = pygame.font.Font(None, 36)
fuente_pequena = pygame.font.Font(None, 24)

# Variables del juego (igual que el original)
hp_jugador = 15
hp_monstruo = 15

# Posiciones de los personajes
jugador_x = 150
jugador_y = 250
monstruo_x = 550
monstruo_y = 250

# Variables para animación
animacion_jugador = False
animacion_monstruo = False
tiempo_animacion = 0

# Mensaje actual
mensaje = "⚔️ Arena Python - Elige tu acción"

# Estados del juego
TURNO_JUGADOR = 0
TURNO_MONSTRUO = 1
estado = TURNO_JUGADOR

# Función para dibujar guerrero
def dibujar_guerrero(x, y, offset_x=0):
    # Cuerpo
    pygame.draw.rect(ventana, AZUL, (x + offset_x, y + 40, 60, 60))
    # Cabeza
    pygame.draw.circle(ventana, (255, 224, 189), (x + 30 + offset_x, y + 20), 15)
    # Ojos
    pygame.draw.circle(ventana, NEGRO, (x + 25 + offset_x, y + 15), 2)
    pygame.draw.circle(ventana, NEGRO, (x + 35 + offset_x, y + 15), 2)
    # Boca
    pygame.draw.arc(ventana, NEGRO, (x + 25 + offset_x, y + 18, 10, 5), 0, 3.14, 1)
    # Espada
    pygame.draw.rect(ventana, GRIS, (x + 50 + offset_x, y + 30, 20, 4))
    pygame.draw.rect(ventana, (139, 69, 19), (x + 65 + offset_x, y + 25, 4, 14))
    # Brazos
    pygame.draw.line(ventana, (255, 224, 189), (x + 15 + offset_x, y + 50), (x + 5 + offset_x, y + 45), 3)
    pygame.draw.line(ventana, (255, 224, 189), (x + 45 + offset_x, y + 50), (x + 55 + offset_x, y + 45), 3)

# Función para dibujar monstruo
def dibujar_monstruo(x, y, offset_x=0):
    # Cuerpo
    pygame.draw.rect(ventana, ROJO, (x + offset_x, y + 40, 60, 60))
    # Cabeza
    pygame.draw.circle(ventana, (139, 69, 19), (x + 30 + offset_x, y + 20), 18)
    # Ojos rojos
    pygame.draw.circle(ventana, (255, 0, 0), (x + 25 + offset_x, y + 15), 3)
    pygame.draw.circle(ventana, (255, 0, 0), (x + 35 + offset_x, y + 15), 3)
    # Boca
    pygame.draw.arc(ventana, NEGRO, (x + 25 + offset_x, y + 20, 10, 8), 3.14, 0, 2)
    # Cuernos
    pygame.draw.polygon(ventana, NEGRO, [(x + 20 + offset_x, y + 5), (x + 25 + offset_x, y - 5), (x + 30 + offset_x, y + 5)])
    pygame.draw.polygon(ventana, NEGRO, [(x + 35 + offset_x, y + 5), (x + 40 + offset_x, y - 5), (x + 45 + offset_x, y + 5)])
    # Brazos con garras
    pygame.draw.line(ventana, (139, 69, 19), (x + 10 + offset_x, y + 50), (x + offset_x, y + 55), 4)
    pygame.draw.line(ventana, (139, 69, 19), (x + 50 + offset_x, y + 50), (x + 60 + offset_x, y + 55), 4)

# Función para dibujar botones
def dibujar_boton(x, y, ancho, alto, texto, color):
    pygame.draw.rect(ventana, color, (x, y, ancho, alto))
    pygame.draw.rect(ventana, BLANCO, (x, y, ancho, alto), 2)
    texto_boton = fuente.render(texto, True, BLANCO)
    ventana.blit(texto_boton, (x + 20, y + 10))

# Función para verificar si se hizo clic en un botón
def clic_en_boton(x, y, ancho, alto, pos_mouse):
    return x <= pos_mouse[0] <= x + ancho and y <= pos_mouse[1] <= y + alto

# Función para dibujar barras de vida
def dibujar_barra_vida(x, y, hp, max_hp, color):
    # Fondo de la barra
    pygame.draw.rect(ventana, GRIS, (x, y, 200, 20))
    # Barra de vida (evitar valores negativos)
    hp = max(0, hp)
    ancho_vida = (hp / max_hp) * 200
    pygame.draw.rect(ventana, color, (x, y, ancho_vida, 20))
    # Texto de HP
    texto_hp = fuente_pequena.render(f"HP: {hp}/{max_hp}", True, BLANCO)
    ventana.blit(texto_hp, (x, y - 25))

# Bucle principal del juego
reloj = pygame.time.Clock()
jugando = True

while jugando:
    # Manejar eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False
        elif evento.type == pygame.MOUSEBUTTONDOWN and estado == TURNO_JUGADOR:
            pos_mouse = pygame.mouse.get_pos()
            
            # Botón ATACAR
            if clic_en_boton(200, 500, 150, 50, pos_mouse):
                dano = random.randint(4, 10)
                hp_monstruo -= dano
                mensaje = f"Pegas y haces {dano} de daño!"
                animacion_monstruo = True
                tiempo_animacion = 10
                estado = TURNO_MONSTRUO
            
            # Botón CURAR
            elif clic_en_boton(450, 500, 150, 50, pos_mouse):
                cura = random.randint(3, 8)
                hp_jugador += cura
                mensaje = f"Te curas {cura} puntos de vida!"
                estado = TURNO_MONSTRUO

    # Lógica del turno del monstruo
    if estado == TURNO_MONSTRUO and not animacion_monstruo:
        dano_m = random.randint(3, 9)
        hp_jugador -= dano_m
        mensaje = f"El monstruo te pega {dano_m} de daño!"
        animacion_jugador = True
        tiempo_animacion = 10
        estado = TURNO_JUGADOR

    # Actualizar animaciones
    if animacion_jugador:
        tiempo_animacion -= 1
        if tiempo_animacion <= 0:
            animacion_jugador = False
    
    if animacion_monstruo:
        tiempo_animacion -= 1
        if tiempo_animacion <= 0:
            animacion_monstruo = False

    # Verificar fin del juego
    if hp_jugador <= 0 or hp_monstruo <= 0:
        if hp_jugador > 0:
            mensaje = "🏆 ¡GANAS! ¡Felicidades!"
        else:
            mensaje = "💀 PIERDES... Inténtalo de nuevo"
        # Mostrar pantalla final con botón salir
        mostrando_final = True
        while mostrando_final:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    mostrando_final = False
                    jugando = False
                elif evento.type == pygame.MOUSEBUTTONDOWN:
                    pos_mouse = pygame.mouse.get_pos()
                    if clic_en_boton(325, 500, 150, 50, pos_mouse):
                        mostrando_final = False
                        jugando = False
            
            # Dibujar pantalla final
            ventana.fill(NEGRO)
            
            # Dibujar personajes finales
            dibujar_guerrero(jugador_x, jugador_y)
            dibujar_monstruo(monstruo_x, monstruo_y)
            
            # Dibujar barras de vida finales
            dibujar_barra_vida(jugador_x, jugador_y - 60, hp_jugador, 15, VERDE)
            dibujar_barra_vida(monstruo_x, monstruo_y - 60, hp_monstruo, 15, VERDE)
            
            # Mensaje final grande
            texto_final = fuente.render(mensaje, True, BLANCO)
            ventana.blit(texto_final, (ANCHO//2 - texto_final.get_width()//2, 200))
            
            # Botón SALIR
            dibujar_boton(325, 500, 150, 50, "SALIR", ROJO)
            
            pygame.display.flip()
            reloj.tick(60)

    # Dibujar todo
    ventana.fill(NEGRO)
    
    # Dibujar personajes
    # Jugador (guerrero)
    offset_x = 10 if animacion_jugador else 0
    dibujar_guerrero(jugador_x, jugador_y, offset_x)
    texto_jugador = fuente.render("GUERRERO", True, BLANCO)
    ventana.blit(texto_jugador, (jugador_x, jugador_y - 40))
    
    # Monstruo
    offset_x = 10 if animacion_monstruo else 0
    dibujar_monstruo(monstruo_x, monstruo_y, offset_x)
    texto_monstruo = fuente.render("MONSTRUO", True, BLANCO)
    ventana.blit(texto_monstruo, (monstruo_x, monstruo_y - 40))
    
    # Dibujar barras de vida
    dibujar_barra_vida(jugador_x, jugador_y - 60, hp_jugador, 15, VERDE)
    dibujar_barra_vida(monstruo_x, monstruo_y - 60, hp_monstruo, 15, VERDE)
    
    # Dibujar mensaje
    texto_mensaje = fuente_pequena.render(mensaje, True, BLANCO)
    ventana.blit(texto_mensaje, (ANCHO//2 - texto_mensaje.get_width()//2, 50))
    
    # Dibujar botones (solo si es turno del jugador)
    if estado == TURNO_JUGADOR and hp_jugador > 0 and hp_monstruo > 0:
        dibujar_boton(200, 500, 150, 50, "ATACAR", AZUL)
        dibujar_boton(450, 500, 150, 50, "CURAR", VERDE)
    
    # Actualizar pantalla
    pygame.display.flip()
    reloj.tick(60)

# Salir del juego
pygame.quit()
sys.exit()