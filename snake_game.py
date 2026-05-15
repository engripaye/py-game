# snake_game.py
# Beautiful Snake Game for Kids 🐍🥚


import pygame
import random
import math
import sys

# =========================
# Initialize
# =========================
pygame.init()

# =========================
# Screen Settings
# =========================
WIDTH = 900
HEIGHT = 650
BLOCK_SIZE = 25

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cute Snake Game")

clock = pygame.time.Clock()
FPS = 11

# =========================
# Colors
# =========================
SKY = (135, 206, 235)
GRASS = (120, 200, 80)

SNAKE_GREEN = (0, 220, 120)
SNAKE_DARK = (0, 160, 90)
SNAKE_LIGHT = (100, 255, 180)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

EGG_WHITE = (255, 250, 240)
EGG_YOLK = (255, 200, 0)

RED = (255, 0, 0)

# =========================
# Fonts
# =========================
font = pygame.font.SysFont("comicsansms", 32)
big_font = pygame.font.SysFont("comicsansms", 70)

# =========================
# Functions
# =========================

def draw_background():
    screen.fill(SKY)

    # Grass ground
    pygame.draw.rect(screen, GRASS, (0, HEIGHT - 120, WIDTH, 120))


def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))


# =========================
# Beautiful Snake
# =========================
def draw_snake(snake_body):

    for i, block in enumerate(snake_body):

        x, y = block

        # Snake body
        pygame.draw.circle(
            screen,
            SNAKE_GREEN,
            (x + BLOCK_SIZE // 2, y + BLOCK_SIZE // 2),
            BLOCK_SIZE // 2
        )

        # Body border
        pygame.draw.circle(
            screen,
            SNAKE_DARK,
            (x + BLOCK_SIZE // 2, y + BLOCK_SIZE // 2),
            BLOCK_SIZE // 2,
            3
        )

        # Cute highlight
        pygame.draw.circle(
            screen,
            SNAKE_LIGHT,
            (x + 8, y + 8),
            5
        )

    # =========================
    # Snake Face
    # =========================
    head_x, head_y = snake_body[-1]

    # Eyes
    pygame.draw.circle(screen, WHITE, (head_x + 8, head_y + 8), 5)
    pygame.draw.circle(screen, WHITE, (head_x + 18, head_y + 8), 5)

    pygame.draw.circle(screen, BLACK, (head_x + 8, head_y + 8), 2)
    pygame.draw.circle(screen, BLACK, (head_x + 18, head_y + 8), 2)

    # Smile
    pygame.draw.arc(
        screen,
        BLACK,
        (head_x + 5, head_y + 10, 15, 10),
        math.radians(20),
        math.radians(160),
        2
    )


# =========================
# Egg Food
# =========================
def draw_egg(x, y):

    # Egg white
    pygame.draw.ellipse(
        screen,
        EGG_WHITE,
        (x, y, BLOCK_SIZE, BLOCK_SIZE + 8)
    )

    # Egg outline
    pygame.draw.ellipse(
        screen,
        BLACK,
        (x, y, BLOCK_SIZE, BLOCK_SIZE + 8),
        2
    )

    # Yolk
    pygame.draw.circle(
        screen,
        EGG_YOLK,
        (x + BLOCK_SIZE // 2, y + BLOCK_SIZE // 2 + 3),
        6
    )


# =========================
# Random Egg Position
# =========================
def random_food():
    x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    y = random.randrange(0, HEIGHT - BLOCK_SIZE - 100, BLOCK_SIZE)
    return x, y


# =========================
# Game Over Screen
# =========================
def game_over(score):

    screen.fill((30, 30, 30))

    draw_text(
        "GAME OVER",
        big_font,
        RED,
        WIDTH // 2 - 190,
        HEIGHT // 3
    )

    draw_text(
        f"Score: {score}",
        font,
        WHITE,
        WIDTH // 2 - 70,
        HEIGHT // 2
    )

    draw_text(
        "Press R to Restart",
        font,
        (255, 255, 0),
        WIDTH // 2 - 130,
        HEIGHT // 2 + 60
    )

    draw_text(
        "Press Q to Quit",
        font,
        (255, 255, 0),
        WIDTH // 2 - 100,
        HEIGHT // 2 + 110
    )

    pygame.display.update()

    waiting = True

    while waiting:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    game_loop()

                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


# =========================
# Main Game
# =========================
def game_loop():

    snake_x = WIDTH // 2
    snake_y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake_body = []
    snake_length = 1

    egg_x, egg_y = random_food()

    score = 0

    running = True

    while running:

        # =========================
        # Events
        # =========================
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x_change = -BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = BLOCK_SIZE
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -BLOCK_SIZE
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = BLOCK_SIZE
                    x_change = 0

        # =========================
        # Move Snake
        # =========================
        snake_x += x_change
        snake_y += y_change

        # =========================
        # Wall Collision
        # =========================
        if (
                snake_x < 0 or
                snake_x >= WIDTH or
                snake_y < 0 or
                snake_y >= HEIGHT - 100
        ):
            game_over(score)

        # =========================
        # Background
        # =========================
        draw_background()

        # =========================
        # Draw Egg
        # =========================
        draw_egg(egg_x, egg_y)

        # =========================
        # Snake Head
        # =========================
        head = [snake_x, snake_y]
        snake_body.append(head)

        if len(snake_body) > snake_length:
            del snake_body[0]

        # =========================
        # Self Collision
        # =========================
        for block in snake_body[:-1]:
            if block == head:
                game_over(score)

        # =========================
        # Draw Snake
        # =========================
        draw_snake(snake_body)

        # =========================
        # Eat Egg
        # =========================
        if snake_x == egg_x and snake_y == egg_y:
            egg_x, egg_y = random_food()
            snake_length += 1
            score += 1

        # =========================
        # Score
        # =========================
        draw_text(f"Eggs: {score}", font, BLACK, 20, 20)

        # =========================
        # Update Screen
        # =========================
        pygame.display.update()

        # =========================
        # FPS
        # =========================
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


# =========================
# Start Game
# =========================
game_loop()