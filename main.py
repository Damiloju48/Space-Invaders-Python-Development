
import pygame
import random

# Screen settings using constants to make the dimensions the same thorughout and easy to change
WIDTH = 500
HEIGHT = 500

# Colours using constants to store the RGB colour values so they can be reused and easily changed
BACKGROUND = (10, 12, 24)
PLAYER_COLOUR = (80, 220, 140)
BULLET_COLOUR = (255, 255, 255)

# Initialise Pygame so its features can be used in the game
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Load alien images
alien_crab = pygame.image.load("images/alien_crab.png").convert_alpha()
alien_squid = pygame.image.load("images/alien_squid.png").convert_alpha()
alien_octopus = pygame.image.load("images/Alien.png").convert_alpha()

# Crop transparent space around the alien artwork
alien_crab = alien_crab.subsurface(alien_crab.get_bounding_rect()).copy()
alien_squid = alien_squid.subsurface(alien_squid.get_bounding_rect()).copy()
alien_octopus = alien_octopus.subsurface(alien_octopus.get_bounding_rect()).copy()

# Resize all aliens to the same dimensions
alien_crab = pygame.transform.scale(alien_crab, (35, 35))
alien_squid = pygame.transform.scale(alien_squid, (35, 35))
alien_octopus = pygame.transform.scale(alien_octopus, (35, 35))


# Create the game window using the screen width and height constants
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# I created a clock object to control the game's frame rate
clock = pygame.time.Clock()

# Player position using a variable to store the player's horizontal position
player_x = 250

# Player lives using an integer variable to keep track of how many lives the player has remaining
player_lives = 3

# Game over status using a Boolean variable because the game can either be running normally or be over
game_over = False


# Bullet list - I used a list because the player needs to be able to fire multiple bullets
bullets = []

# Bullet collision rectangles - I used another list to store the rectangles needed to check bullet collisions with invaders
bullet_rects = []

# Enemy bullet list - I used a separate list to store enemy bullets so they can be managed independently
enemy_bullets = []

# Enemy shooting settings using varuiables to control how often the enemies shoot
enemy_shoot_timer = 0
enemy_shoot_delay = 45

# Invader positions using lists. Each invader has it's own X and Y cooordinates stored in a nested list. Append method adds new invaders to the list. I used a list because the number of invaders can change during the game.
# Create invaders in rows and columns
invaders = []
alien_images = []

# Store the three alien types in row order
alien_types = [alien_squid, alien_crab, alien_octopus]

# Create three rows with five aliens in each row
for row in range(3):
    for column in range(5):
        x = 70 + column * 85
        y = 70 + row * 65

        invaders.append([x, y])
        alien_images.append(alien_types[row])

# Invader movement settings again using varuables 
invader_speed = 1
invader_direction = 1



# I used a Boolean variable to control whether the main game loop should continue
running = True

# I used a while loop so the game continuously updates until the player closes it.
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Fire bullet with Space if game is not over
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append([player_x, 420])

    # Update enemy shooting timer once per game frame
    enemy_shoot_timer += 1

    if enemy_shoot_timer >= enemy_shoot_delay:
        enemy_shoot_timer = 0

        # Find aliens that can shoot from the front row
        front_row_aliens = []

        for invader in invaders:
            blocked = False

            for other_invader in invaders:
                if (other_invader[0] == invader[0] and
                        other_invader[1] > invader[1]):
                    blocked = True
                    break

            if not blocked:
                front_row_aliens.append(invader)

        # Select a random front-row alien to shoot
        if front_row_aliens:
            shooter = random.choice(front_row_aliens)
            enemy_bullets.append([shooter[0] + 25, shooter[1] + 50])

    # Move invaders
       # I used a for loop to update every invader's horizontal position.
    # Multiplying the speed by the direction determines which way they move
    for invader in invaders:
        invader[0] += invader_speed * invader_direction

     # Check right edge if invaders remain
    # I used max() to find the rightmost invader.
    # The condition checks whether it has reached the right edge of the screen.
    # The invaders list is checked first to prevent errors if it becomes empty
    if invaders and max(invader[0] for invader in invaders) >= WIDTH - 50:
        invader_direction = -1

    # Check left edge if invaders remain
    # I used min() to find the leftmost invader.
    # If it reaches the left edge, the direction changes back to the right
    if invaders and min(invader[0] for invader in invaders) <= 0:
        invader_direction = 1
    
   # I used a conditional statement to prevent player movement after Game Over
    if not game_over:
        keys = pygame.key.get_pressed()
# I used a boundary condition to stop the player moving beyond the left & right side
        if keys[pygame.K_LEFT] and player_x > 25:
            player_x -= 5

        if keys[pygame.K_RIGHT] and player_x < 475:
            player_x += 5

          # Move bullets upwards -  I used a for loop because every bullet in the list needs to move independently
    bullet_rects = []

    for bullet in bullets:
        bullet[1] -= 5

        # Create bullet collision rectangle - I used Pygame Rect objects to give each bullet a collision area
        bullet_rect = pygame.Rect(bullet[0] - 2, bullet[1], 4, 10)
        bullet_rects.append(bullet_rect)

    # Move enemy bullets downwards - I used a separate loop because enemy bullets move in the opposite direction
    for bullet in enemy_bullets:
        bullet[1] += 5
    # I used a list comprehension to create a list containing only bullets still on screen.
    # This prevents bullets from remaining in the game after leaving the top
    bullets = [bullet for bullet in bullets if bullet[1] > 0]

    # Background
    screen.fill(BACKGROUND)

    # I used a conditional statement so the message only appears when game_over is True
    if game_over:
        game_over_font = pygame.font.Font(None, 60)
        game_over_text = game_over_font.render("GAME OVER", True, (255, 80, 80))
        screen.blit(game_over_text, (105, 220))

        # Display player lives - I used str() to convert the integer lives value into text so it can be displayed
    font = pygame.font.Font(None, 30)
    lives_text = font.render("Lives: " + str(player_lives), True, (255, 255, 255))
    screen.blit(lives_text, (10, 10))

       # Create player collision rectangle - I used a rectangle to represent the player's collision area.
    # This allows enemy bullets to be checked against the player's position
    player_rect = pygame.Rect(player_x - 25, 420, 50, 30)
   
    # Draw player cannon - I used three rectangles of different sizes to create the appearance of a cannon
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 25, 440, 50, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 15, 430, 30, 10))
    pygame.draw.rect(screen, PLAYER_COLOUR, (player_x - 5, 420, 10, 10))

       # Draw bullets - I used a for loop to draw every bullet currently stored in the player's bullet list
    for bullet in bullets:
        pygame.draw.rect(screen, BULLET_COLOUR, (bullet[0] - 2, bullet[1], 4, 10))

            # Draw enemy bullets - I used a separate loop to draw enemy bullets in red, making them visually different
    for bullet in enemy_bullets:
        pygame.draw.rect(screen, (255, 80, 80), (bullet[0] - 2, bullet[1], 4, 10))

      # Draw invaders by creating a fresh list of collision rectangles for the invaders
    invader_rects = []

 # I used range() and len() to loop through the invaders using their list indexes
    for i in range(len(invaders)):
        invader_rect = pygame.Rect(invaders[i][0], invaders[i][1], 55, 55)
        invader_rects.append(invader_rect)
        screen.blit(alien_images[i], (invaders[i][0], invaders[i][1]))

         # Check for bullet and invader collisions by using nested loops. This checks the bulllets against the invaders 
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

 # I used a copy of the enemy bullet list (using [:]) so bullets can be removed
    # safely while the loop is checking through them
        if enemy_bullet_rect.colliderect(player_rect):
            player_lives -= 1
            player_x = 250
            print("Player hit!")
            enemy_bullets.remove(bullet)
 # Check whether the player has run out of lives.
            # If lives are zero or lower, change the game over Boolean to True
            if player_lives <= 0:
                game_over = True

            

# Updates the entire game window so the latest frame and changes are visible to the player.
 # pygame.display.flip()
    pygame.display.flip()
     # Limit the game to approximately 60 frames per second using the clock.
    clock.tick(60)

pygame.quit()

