
import pygame

# Screen settings
WIDTH = 500
HEIGHT = 500

# Colours
BACKGROUND = (10, 12, 24)
PLAYER_COLOUR = (80, 220, 140)
BULLET_COLOUR = (255, 255, 255)

pygame.init()

# Load alien images
alien_crab = pygame.image.load("images/alien_crab.png")
alien_squid = pygame.image.load("images/alien_squid.png")
alien_octopus = pygame.image.load("images/Alien.png")

# Resize alien images
alien_crab = pygame.transform.scale(alien_crab, (50, 50))
alien_squid = pygame.transform.scale(alien_squid, (55, 55))
alien_octopus = pygame.transform.scale(alien_octopus, (55, 55))



screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

# Player position
player_x = 250

# Player lives
player_lives = 3

# Game over status
game_over = False


# Bullet list
bullets = []

# Bullet collision rectangles
bullet_rects = []

# Enemy bullet list
enemy_bullets = []

# Enemy shooting settings
enemy_shoot_timer = 0
enemy_shoot_delay = 60

# Invader positions
invaders = []
invaders.append([100, 80])
invaders.append([180, 80])
invaders.append([260, 80])
invaders.append([340, 80])
invaders.append([420, 80])

# Invader movement settings
invader_speed = 1
invader_direction = 1

# Alien images for each invader
alien_images = [alien_crab, alien_squid, alien_octopus, alien_crab, alien_squid]

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

                # Fire bullet with Space if game is not over
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append([player_x, 420])

             # Update enemy shooting timer
    enemy_shoot_timer += 1


    if enemy_shoot_timer >= enemy_shoot_delay:
        enemy_shoot_timer = 0

        if len(invaders) > 0:
            shooter = invaders[0]
            enemy_bullets.append([shooter[0] + 25, shooter[1] + 50])
     
     
       # Move invaders
    for invader in invaders:
        invader[0] += invader_speed * invader_direction

    # Check right edge if invaders remain
    if invaders and max(invader[0] for invader in invaders) >= WIDTH - 50:
        invader_direction = -1

    # Check left edge if invaders remain
    if invaders and min(invader[0] for invader in invaders) <= 0:
        invader_direction = 1
    
   # Move player if game is not over
    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player_x > 25:
            player_x -= 5

        if keys[pygame.K_RIGHT] and player_x < 475:
            player_x += 5

          # Move bullets upwards
    bullet_rects = []

    for bullet in bullets:
        bullet[1] -= 5

        # Create bullet collision rectangle
        bullet_rect = pygame.Rect(bullet[0] - 2, bullet[1], 4, 10)
        bullet_rects.append(bullet_rect)

    # Move enemy bullets downwards
    for bullet in enemy_bullets:
        bullet[1] += 5
    # Remove bullets off the screen
    bullets = [bullet for bullet in bullets if bullet[1] > 0]

    # Background
    screen.fill(BACKGROUND)

    # Display Game Over message
    if game_over:
        game_over_font = pygame.font.Font(None, 60)
        game_over_text = game_over_font.render("GAME OVER", True, (255, 80, 80))
        screen.blit(game_over_text, (105, 220))

        # Display player lives
    font = pygame.font.Font(None, 30)
    lives_text = font.render("Lives: " + str(player_lives), True, (255, 255, 255))
    screen.blit(lives_text, (10, 10))

       # Create player collision rectangle
    player_rect = pygame.Rect(player_x - 25, 420, 50, 30)
   
    # Draw player cannon
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 25, 440, 50, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 15, 430, 30, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 5, 420, 10, 10))

       # Draw bullets
    for bullet in bullets:
        pygame.draw.rect(screen, BULLET_COLOUR, (bullet[0] - 2, bullet[1], 4, 10))

            # Draw enemy bullets
    for bullet in enemy_bullets:
        pygame.draw.rect(screen, (255, 80, 80), (bullet[0] - 2, bullet[1], 4, 10))

      # Draw invaders
    invader_rects = []

    for i in range(len(invaders)):
        invader_rect = pygame.Rect(invaders[i][0], invaders[i][1], 55, 55)
        invader_rects.append(invader_rect)
        screen.blit(alien_images[i], (invaders[i][0], invaders[i][1]))

         # Check for bullet and invader collisions
    for bullet_index in range(len(bullet_rects)):
        for i in range(len(invader_rects)):
            if bullet_rects[bullet_index].colliderect(invader_rects[i]):
                del invaders[i]
                del alien_images[i]
                del bullets[bullet_index]
                break

                   # Check for enemy bullet and player collisions
    for bullet in enemy_bullets[:]:
        enemy_bullet_rect = pygame.Rect(bullet[0] - 2, bullet[1], 4, 10)

        if enemy_bullet_rect.colliderect(player_rect):
            player_lives -= 1
            player_x = 250
            print("Player hit!")
            enemy_bullets.remove(bullet)

            if player_lives <= 0:
                game_over = True

            


    pygame.display.flip()
    clock.tick(60)

pygame.quit()

