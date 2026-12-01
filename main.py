
import pygame

pygame.init()

screen = pygame.display.set_mode([500, 500])

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Black background
    screen.fill([0, 0, 0])

    # Green character
    pygame.draw.circle(screen, (0, 255, 0), (250, 250), 75)

    pygame.display.flip()

pygame.quit()
pygame.display.quit()
