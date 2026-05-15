# ULTIMATE KIDS SNAKE GAME 🐉🦖🥚
# Features:
# ✅ Animated tongue
# ✅ Sound effects
# ✅ Cartoon background
# ✅ Different egg types
# ✅ Power-ups
# ✅ Baby dragon snake
# ✅ Dinosaur theme
# ✅ Multiplayer mode

import pygame
import random
import math
import sys

pygame.init()
pygame.mixer.init()

# ==========================================
# SCREEN
# ==========================================
WIDTH = 1100
HEIGHT = 700
BLOCK = 25

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Baby Dragon Snake Adventure")

clock = pygame.time.Clock()
FPS = 12

# ==========================================
# COLORS
# ==========================================
SKY = (120, 200, 255)
GRASS = (100, 200, 100)
MOUNTAIN = (120, 120, 120)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

GREEN = (0, 220, 120)
DARK_GREEN = (0, 150, 80)
LIGHT_GREEN = (100, 255, 180)

RED = (255, 0, 0)
YELLOW = (255, 210, 0)
BLUE = (0, 120, 255)
PURPLE = (180, 0, 255)

# ==========================================
# FONTS
# ==========================================
font = pygame.font.SysFont("comicsansms", 30)
big_font = pygame.font.SysFont("comicsansms", 65)

# ==========================================
# SOUNDS
# ==========================================
# Optional:
# Put .wav files in same folder
# eat.wav
# power.wav
# gameover.wav

try:
    eat_sound = pygame.mixer.Sound("eat.wav")
    power_sound = pygame.mixer.Sound("power.wav")
    gameover_sound = pygame.mixer.Sound("gameover.wav")
except:
    eat_sound = None
    power_sound = None
    gameover_sound = None


# ==========================================
# BACKGROUND
# ==========================================
def draw_background():

    # Sky
    screen.fill(SKY)

    # Mountains
    pygame.draw.polygon(
        screen,
        MOUNTAIN,
        [(0, 350), (200, 150), (400, 350)]
    )

    pygame.draw.polygon(
        screen,
        (90, 90, 90),
        [(300, 350), (550, 100), (800, 350)]
    )

    pygame.draw.polygon(
        screen,
        (140, 140, 140),
        [(700, 350), (950, 180), (1200, 350)]
    )

    # Grass
    pygame.draw.rect(screen, GRASS, (0, HEIGHT - 150, WIDTH, 150))

    # Clouds
    pygame.draw.circle(screen, WHITE, (200, 100), 35)
    pygame.draw.circle(screen, WHITE, (240, 100), 40)
    pygame.draw.circle(screen, WHITE, (280, 100), 35)

    pygame.draw.circle(screen, WHITE, (700, 120), 35)
    pygame.draw.circle(screen, WHITE, (740, 120), 40)
    pygame.draw.circle(screen, WHITE, (780, 120), 35)


# ==========================================
# TEXT
# ==========================================
def draw_text(text, color, x, y, f=font):
    img = f.render(text, True, color)
    screen.blit(img, (x, y))


# ==========================================
# EGG TYPES
# ==========================================
EGG_TYPES = [
    {"color": YELLOW, "score": 1},
    {"color": BLUE, "score": 2},
    {"color": PURPLE, "score": 3},
]

def random_egg():
    egg = random.choice(EGG_TYPES)

    x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    y = random.randrange(0, HEIGHT - BLOCK - 150, BLOCK)

    return {
        "x": x,
        "y": y,
        "color": egg["color"],
        "score": egg["score"]
    }


# ==========================================
# DRAW EGG
# ==========================================
def draw_egg(egg):

    x = egg["x"]
    y = egg["y"]

    pygame.draw.ellipse(
        screen,
        WHITE,
        (x, y, BLOCK, BLOCK + 10)
    )

    pygame.draw.ellipse(
        screen,
        BLACK,
        (x, y, BLOCK, BLOCK + 10),
        2
    )

    pygame.draw.circle(
        screen,
        egg["color"],
        (x + BLOCK // 2, y + BLOCK // 2 + 3),
        7
    )


# ==========================================
# POWER-UP
# ==========================================
def random_power():

    x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    y = random.randrange(0, HEIGHT - BLOCK - 150, BLOCK)

    return {"x": x, "y": y}


def draw_power(power):

    pygame.draw.circle(
        screen,
        (255, 255, 0),
        (power["x"] + BLOCK // 2, power["y"] + BLOCK // 2),
        12
    )

    pygame.draw.circle(
        screen,
        RED,
        (power["x"] + BLOCK // 2, power["y"] + BLOCK // 2),
        5
    )


# ==========================================
# BABY DRAGON SNAKE
# ==========================================
def draw_dragon(snake, direction, tongue_frame, color_main):

    for i, part in enumerate(snake):

        x, y = part

        # Dragon body
        pygame.draw.circle(
            screen,
            color_main,
            (x + BLOCK // 2, y + BLOCK // 2),
            BLOCK // 2
        )

        pygame.draw.circle(
            screen,
            DARK_GREEN,
            (x + BLOCK // 2, y + BLOCK // 2),
            BLOCK // 2,
            3
        )

        # Dragon spikes
        pygame.draw.polygon(
            screen,
            RED,
            [
                (x + 5, y + 8),
                (x + 12, y - 5),
                (x + 20, y + 8)
            ]
        )

    # HEAD
    hx, hy = snake[-1]

    # Eyes
    pygame.draw.circle(screen, WHITE, (hx + 8, hy + 8), 5)
    pygame.draw.circle(screen, WHITE, (hx + 18, hy + 8), 5)

    pygame.draw.circle(screen, BLACK, (hx + 8, hy + 8), 2)
    pygame.draw.circle(screen, BLACK, (hx + 18, hy + 8), 2)

    # Nostrils
    pygame.draw.circle(screen, BLACK, (hx + 10, hy + 18), 2)
    pygame.draw.circle(screen, BLACK, (hx + 16, hy + 18), 2)

    # ==========================================
    # ANIMATED TONGUE 👅
    # ==========================================
    if tongue_frame:

        if direction == "RIGHT":
            pygame.draw.line(
                screen,
                RED,
                (hx + 25, hy + 15),
                (hx + 38, hy + 15),
                3
            )

        elif direction == "LEFT":
            pygame.draw.line(
                screen,
                RED,
                (hx, hy + 15),
                (hx - 13, hy + 15),
                3
            )

        elif direction == "UP":
            pygame.draw.line(
                screen,
                RED,
                (hx + 13, hy),
                (hx + 13, hy - 13),
                3
            )

        elif direction == "DOWN":
            pygame.draw.line(
                screen,
                RED,
                (hx + 13, hy + 25),
                (hx + 13, hy + 38),
                3
            )


# ==========================================
# GAME OVER
# ==========================================
def game_over(score):

    if gameover_sound:
        gameover_sound.play()

    screen.fill((20, 20, 20))

    draw_text(
        "DINOSAUR DRAGON LOST!",
        RED,
        WIDTH // 2 - 260,
        HEIGHT // 3,
        big_font
    )

    draw_text(
        f"Final Score: {score}",
        WHITE,
        WIDTH // 2 - 120,
        HEIGHT // 2
    )

    draw_text(
        "Press R to Restart",
        YELLOW,
        WIDTH // 2 - 140,
        HEIGHT // 2 + 60
    )

    draw_text(
        "Press Q to Quit",
        YELLOW,
        WIDTH // 2 - 110,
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


# ==========================================
# MAIN GAME
# ==========================================
def game_loop():

    # PLAYER 1
    x1 = 300
    y1 = 300

    dx1 = 0
    dy1 = 0

    snake1 = []
    len1 = 1

    direction1 = "RIGHT"

    # PLAYER 2
    x2 = 700
    y2 = 300

    dx2 = 0
    dy2 = 0

    snake2 = []
    len2 = 1

    direction2 = "LEFT"

    # FOOD
    egg = random_egg()

    # POWER-UP
    power = random_power()
    speed_boost = False
    boost_timer = 0

    # SCORE
    score1 = 0
    score2 = 0

    tongue_counter = 0

    running = True

    while running:

        tongue_counter += 1

        tongue_frame = tongue_counter % 10 < 5

        # ==========================================
        # EVENTS
        # ==========================================
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                # PLAYER 1
                if event.key == pygame.K_LEFT:
                    dx1 = -BLOCK
                    dy1 = 0
                    direction1 = "LEFT"

                elif event.key == pygame.K_RIGHT:
                    dx1 = BLOCK
                    dy1 = 0
                    direction1 = "RIGHT"

                elif event.key == pygame.K_UP:
                    dy1 = -BLOCK
                    dx1 = 0
                    direction1 = "UP"

                elif event.key == pygame.K_DOWN:
                    dy1 = BLOCK
                    dx1 = 0
                    direction1 = "DOWN"

                # PLAYER 2 (WASD)
                elif event.key == pygame.K_a:
                    dx2 = -BLOCK
                    dy2 = 0
                    direction2 = "LEFT"

                elif event.key == pygame.K_d:
                    dx2 = BLOCK
                    dy2 = 0
                    direction2 = "RIGHT"

                elif event.key == pygame.K_w:
                    dy2 = -BLOCK
                    dx2 = 0
                    direction2 = "UP"

                elif event.key == pygame.K_s:
                    dy2 = BLOCK
                    dx2 = 0
                    direction2 = "DOWN"

        # ==========================================
        # MOVE
        # ==========================================
        x1 += dx1
        y1 += dy1

        x2 += dx2
        y2 += dy2

        # ==========================================
        # COLLISION
        # ==========================================
        if (
                x1 < 0 or
                x1 >= WIDTH or
                y1 < 0 or
                y1 >= HEIGHT - 150
        ):
            game_over(score1)

        if (
                x2 < 0 or
                x2 >= WIDTH or
                y2 < 0 or
                y2 >= HEIGHT - 150
        ):
            game_over(score2)

        # ==========================================
        # DRAW
        # ==========================================
        draw_background()

        draw_egg(egg)
        draw_power(power)

        # ==========================================
        # PLAYER 1 BODY
        # ==========================================
        head1 = [x1, y1]
        snake1.append(head1)

        if len(snake1) > len1:
            del snake1[0]

        # ==========================================
        # PLAYER 2 BODY
        # ==========================================
        head2 = [x2, y2]
        snake2.append(head2)

        if len(snake2) > len2:
            del snake2[0]

        # ==========================================
        # DRAW DRAGONS
        # ==========================================
        draw_dragon(
            snake1,
            direction1,
            tongue_frame,
            GREEN
        )

        draw_dragon(
            snake2,
            direction2,
            tongue_frame,
            (0, 150, 255)
        )

        # ==========================================
        # EAT EGG
        # ==========================================
        if x1 == egg["x"] and y1 == egg["y"]:

            if eat_sound:
                eat_sound.play()

            len1 += 1
            score1 += egg["score"]

            egg = random_egg()

        if x2 == egg["x"] and y2 == egg["y"]:

            if eat_sound:
                eat_sound.play()

            len2 += 1
            score2 += egg["score"]

            egg = random_egg()

        # ==========================================
        # POWER-UP
        # ==========================================
        if x1 == power["x"] and y1 == power["y"]:

            if power_sound:
                power_sound.play()

            speed_boost = True
            boost_timer = 120

            power = random_power()

        # ==========================================
        # BOOST TIMER
        # ==========================================
        if speed_boost:
            boost_timer -= 1

            if boost_timer <= 0:
                speed_boost = False

        # ==========================================
        # SCORES
        # ==========================================
        draw_text(f"Dragon 1: {score1}", BLACK, 20, 20)
        draw_text(f"Dragon 2: {score2}", BLACK, 20, 60)

        if speed_boost:
            draw_text("⚡ SPEED BOOST!", RED, WIDTH // 2 - 100, 20)

        pygame.display.update()

        # ==========================================
        # SPEED
        # ==========================================
        if speed_boost:
            clock.tick(FPS + 6)
        else:
            clock.tick(FPS)

    pygame.quit()
    sys.exit()


# ==========================================
# START GAME
# ==========================================
game_loop()