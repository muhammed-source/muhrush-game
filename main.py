
import pygame

pygame.init()

# Ekran ayarları
cell_width = 32
cell_height = 32

size_w = 20
size_h = 22

WIDTH = cell_width * size_w
HEIGHT = cell_height * size_h

FPS = 30

ekran = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Muhrush")

font = pygame.font.SysFont(None, 70)
yazi = font.render("Deneme", True, (255, 255, 255))

saat = pygame.time.Clock()
calisiyor = True

while calisiyor:
    for olay in pygame.event.get():
        if olay.type == pygame.QUIT:
            calisiyor = False

    ekran.fill((0, 0, 0))

    yazi_rect = yazi.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    ekran.blit(yazi, yazi_rect)

    pygame.display.update()
    saat.tick(FPS)

pygame.quit()

          
