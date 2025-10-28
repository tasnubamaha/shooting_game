import pygame

# Initialize Pygame
pygame.init()

# Screen setup
screen_size = [360, 600]
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("Space Shooter (No Images)")

# Colors (RGB)
background_color = (0, 0, 30)
spaceship_color = (0, 255, 0)
bullet_color = (255, 255, 0)
planet_colors = [(255, 0, 0), (0, 0, 255), (255, 128, 0)]

# Game variables
bullet_y = 500
fired = False

p_index = 0
planet_color = planet_colors[p_index]
planet_x = 140
move_direction = 'right'

keep_alive = True
clock = pygame.time.Clock()

# Main game loop
while keep_alive:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            keep_alive = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        fired = True

    # Bullet movement
    if fired:
        bullet_y -= 5
        if bullet_y <= 50:
            fired = False
            bullet_y = 500

    # Draw background
    screen.fill(background_color)

    # Draw spaceship (rectangle)
    pygame.draw.rect(screen, spaceship_color, (160, 500, 40, 40))

    # Draw bullet (small rectangle)
    pygame.draw.rect(screen, bullet_color, (180, bullet_y, 10, 20))

    # Move planet
    if move_direction == 'right':
        planet_x += 5
        if planet_x >= 300:
            move_direction = 'left'
    else:
        planet_x -= 5
        if planet_x <= 0:
            move_direction = 'right'

    # Draw planet (circle)
    pygame.draw.circle(screen, planet_color, (planet_x + 20, 70), 20)

    # Collision detection
    if bullet_y < 100 and abs(planet_x - 160) < 40:
        p_index += 1
        if p_index < len(planet_colors):
            planet_color = planet_colors[p_index]
            planet_x = 10
        else:
            print('YOU WIN!')
            keep_alive = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
