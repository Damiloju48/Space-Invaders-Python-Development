
import pygame

# Window settings
WIDTH = 500
HEIGHT = 500

# Colours
BACKGROUND = (10, 12, 24)
PLAYER_COLOUR = (80, 220, 140)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw background
    screen.fill(BACKGROUND)

    # Draw player cannon
    pygame.draw.rect(screen, PLAYER_COLOUR, (225, 440, 50, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (235, 430, 30, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (245, 420, 10, 10))

    pygame.display.flip()

pygame.quit()
