import math
import os
import random
import sys
import pygame

pygame.init()
pygame.mixer.init()
ANCHO, ALTO = 850, 750
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Ado Digital // ASCII")
reloj = pygame.time.Clock()

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ado.png")
if not os.path.exists(ruta):
    print("Pon 'ado.png' en la misma carpeta, genio.")
    sys.exit()

img = pygame.image.load(ruta).convert_alpha()

ruta_audio = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ado.mp3")
if not os.path.exists(ruta_audio):
    print("Pon 'ado.mp3' en la misma carpeta.")
    pygame.quit()
    sys.exit()

pygame.mixer.music.load(ruta_audio)
pygame.mixer.music.play(-1)

celda = 8

# Calcula la escala para que QUEPA TODA sin recortarse
margen = 30
escala_x = (ANCHO - margen * 2) / img.get_width()
escala_y = (ALTO - margen * 2) / img.get_height()
escala = min(escala_x, escala_y)

cols = int((img.get_width() * escala) / celda)
filas = int((img.get_height() * escala) / celda)
img_mini = pygame.transform.smoothscale(img, (cols, filas))

fuente = pygame.font.SysFont("consolas", celda + 2, bold=True)
chars = "01"

offset_x = (ANCHO - cols * celda) // 2
offset_y = (ALTO - filas * celda) // 2

puntos = []
for y in range(filas):
    for x in range(cols):
        c = img_mini.get_at((x, y))
        if c.a > 120:
            brillo = (c.r + c.g + c.b) / 3
            if brillo > 15:
                puntos.append([
                    offset_x + x * celda,
                    offset_y + y * celda,
                    (c.r, c.g, c.b),
                    random.uniform(0, 6.28),
                ])

t = 0.0
while True:
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t += 0.05
    pantalla.fill((4, 4, 8))
    flotacion = math.sin(t * 1.1) * 10

    for px, py, col, fase in puntos:
        simb = random.choice(chars) if random.random() > 0.85 else chars[int(t * 3 + fase) % len(chars)]
        dy = flotacion + math.sin(t * 2 + fase) * 1.5
        txt = fuente.render(simb, True, col)
        pantalla.blit(txt, (px, py + dy))

    pygame.display.flip()
    reloj.tick(30)