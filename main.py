import pygame

# Window settings
WIDTH = 500
HEIGHT = 500

# Colours
BACKGROUND = (10, 12, 24)
PLAYER_COLOUR = (80, 220, 140)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("COM4008 Movement Prototype")

clock = pygame.time.Clock()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw background
    screen.fill(BACKGROUND)

    # Draw player placeholder
    pygame.draw.circle(screen, PLAYER_COLOUR, (250, 420), 25)

    pygame.display.flip()

    # Limit game to 60 frames per second
    clock.tick(60)

pygame.quit()
