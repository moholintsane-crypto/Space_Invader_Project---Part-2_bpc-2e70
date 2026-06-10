import pygame
import sys

# Initialize Pygame engine
pygame.init()

# Game Configurations
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors (RGB format)
BG_COLOR = (30, 30, 40)
PLAYER_COLOR = (52, 152, 219)
TEXT_COLOR = (255, 255, 255)

# Initialize Screen and Clock
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Level Up This Game")
clock = pygame.time.Clock()

# Game Variables
player_x = SCREEN_WIDTH // 2
player_y = SCREEN_HEIGHT // 2
player_speed = 5
game_level = 1
score = 0

# Set Up Font for Text
font = pygame.font.SysFont("Arial", 36)

# Main Game Loop
running = True
while running:
    # 1. Event Handling (Checking inputs/actions)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 2. Movement Inputs (Keyboard control)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_y += player_speed

    # 3. Game Logic (Leveling Up Mechanic)
    # Simulation: Simulating a score increase; increments level every 500 points
    score += 1
    if score % 500 == 0:
        game_level += 1
        player_speed += 1  # Make player move faster when they level up

    # 4. Rendering / Drawing Visuals
    screen.fill(BG_COLOR)  # Clear screen with background color
    
    # Draw Player (A 50x50 pixel square)
    pygame.draw.rect(screen, PLAYER_COLOR, (player_x, player_y, 50, 50))
    
    # Render Text Elements
    level_text = font.render(f"Level: {game_level}", True, TEXT_COLOR)
    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    
    # Blit (draw) text to the screen positions
    screen.blit(level_text, (20, 20))
    screen.blit(score_text, (20, 60))

    # Update Display and maintain frame rate
    pygame.display.flip()
    clock.tick(FPS)

# Clean exit
pygame.quit()
sys.exit()
