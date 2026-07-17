import pygame

# Initialize Pygame
pygame.init()

# Screen size
WIDTH = 800
HEIGHT = 600

# Create game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Rectangular Sprites")

# Colours
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Clock
clock = pygame.time.Clock()

# Sprite class
class RectangleSprite(pygame.sprite.Sprite):
    def __init__(self, colour, x, y):
        super().__init__()
        self.image = pygame.Surface((80, 80))
        self.image.fill(colour)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# Create two sprites
player = RectangleSprite(RED, 100, 100)
enemy = RectangleSprite(BLUE, 500, 300)

# Sprite group
all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(enemy)

# Movement speed
speed = 5

# Game loop
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.rect.x -= speed

    if keys[pygame.K_RIGHT]:
        player.rect.x += speed

    if keys[pygame.K_UP]:
        player.rect.y -= speed

    if keys[pygame.K_DOWN]:
        player.rect.y += speed

    # Keep player inside the screen
    if player.rect.left < 0:
        player.rect.left = 0
    if player.rect.right > WIDTH:
        player.rect.right = WIDTH
    if player.rect.top < 0:
        player.rect.top = 0
    if player.rect.bottom > HEIGHT:
        player.rect.bottom = HEIGHT

    # Draw everything
    screen.fill(WHITE)
    all_sprites.draw(screen)

    pygame.display.update()

pygame.quit()