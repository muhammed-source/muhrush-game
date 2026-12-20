import pygame

pygame.init()

ekran = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Muhrush")

font = pygame.font.SysFont(None, 70)
yazi = font.render("Deneme", True, (255, 255, 255))

calisiyor = True

while calisiyor:
    for olay in pygame.event.get():
        if olay.type == pygame.QUIT:
            calisiyor = False

    ekran.fill((0, 0, 0))
    ekran.blit(yazi, (340, 270))

    pygame.display.update()

pygame.quit()
