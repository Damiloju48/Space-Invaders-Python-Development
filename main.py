
import pygame

# Window settings
WIDTH = 500
HEIGHT = 500

# Colours
BACKGROUND = (10, 12, 24)
PLAYER_COLOUR = (80, 220, 140)
BULLET_COLOUR = (255, 255, 255)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

# Player position
player_x = 250

# Bullet list
bullets = []

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Fire bullet with Space
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x, 420])

    # Move player
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player_x > 25:
        player_x -= 5

    if keys[pygame.K_RIGHT] and player_x < 475:
        player_x += 5

    # Move bullets upwards
    for bullet in bullets:
        bullet[1] -= 5

    # Remove bullets off the screen
    bullets = [bullet for bullet in bullets if bullet[1] > 0]

    # Draw background
    screen.fill(BACKGROUND)

    # Draw player cannon
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 25, 440, 50, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 15, 430, 30, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 5, 420, 10, 10))

    # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, BULLET_COLOUR, (bullet[0] - 2, bullet[1], 4, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

