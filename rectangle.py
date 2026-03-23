import pygame
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Rectangles Game")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Create TWO rectangles
rect1 = pygame.Rect(100, 100, 80, 80)   # controllable rectangle
rect2 = pygame.Rect(400, 250, 120, 60)  # second rectangle (static)

# Movement speed
speed = 5

# Game loop
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key controls for rect1
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        rect1.x -= speed
    if keys[pygame.K_RIGHT]:
        rect1.x += speed
    if keys[pygame.K_UP]:
        rect1.y -= speed
    if keys[pygame.K_DOWN]:
        rect1.y += speed

    # Draw BOTH rectangles
    pygame.draw.rect(screen, BLUE, rect1)   # moving rectangle
    pygame.draw.rect(screen, GREEN, rect2)  # static rectangle

    # Update display
    pygame.display.update()

# Quit pygame
pygame.quit()
sys.exit()