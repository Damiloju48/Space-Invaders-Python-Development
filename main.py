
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

# Player starting position
player_x = 225

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x = player_x - 5

    if keys[pygame.K_RIGHT]:
        player_x = player_x + 5

    # Keep player inside the screen
    if player_x < 0:
        player_x = 0

    if player_x > 450:
        player_x = 450

    # Draw background
    screen.fill(BACKGROUND)

    # Draw player cannon
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x, 440, 50, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x + 10, 430, 30, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x + 20, 420, 10, 10))

    pygame.display.flip()

    pygame.time.Clock().tick(60)

pygame.quit()

