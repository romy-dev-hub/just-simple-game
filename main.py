import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Blocks")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Player setup
player = pygame.Rect(WIDTH // 2, HEIGHT - 50, 40, 40)
player_speed = 5

# Enemy setup
enemies = []
enemy_speed = 5
spawn_timer = 0

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed

    # Enemy spawning
    spawn_timer += 1
    if spawn_timer > 30:  # every half second
        spawn_timer = 0
        enemy = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
        enemies.append(enemy)

    # Move enemies
    for enemy in enemies[:]:
        enemy.y += enemy_speed
        if enemy.top > HEIGHT:
            enemies.remove(enemy)

    # Collision check
    for enemy in enemies:
        if player.colliderect(enemy):
            running = False

    # Update score
    score += 1
    score_text = font.render(f"Score: {score}", True, BLACK)

    # Draw everything
    pygame.draw.rect(screen, RED, player)
    for enemy in enemies:
        pygame.draw.rect(screen, BLACK, enemy)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
