import pygame
import random
import sys
import os

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL = 20
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

GREEN = (0, 255, 0)
DARK_GREEN = (0, 180, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

FPS = 4
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 28, bold=True)
big_font = pygame.font.SysFont("arial", 48, bold=True)

def load_high_score():
    if not os.path.exists("highscore.txt"):
        with open("highscore.txt", "w") as f:
            f.write("0")
    with open("highscore.txt", "r") as f:
        return int(f.read())

def save_high_score(score):
    high = load_high_score()
    if score > high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))

def draw_snake(snake_body):
    for segment in snake_body:
        pygame.draw.rect(WIN, GREEN, (segment[0], segment[1], CELL, CELL))
        pygame.draw.rect(WIN, DARK_GREEN, (segment[0], segment[1], CELL, CELL), 2)


def main_game():
    global FPS
    FPS = 4 

    snake_pos = [WIDTH // 2, HEIGHT // 2]
    snake_body = [[snake_pos[0], snake_pos[1]]]

    direction = "RIGHT"
    change_to = direction

    food_pos = [random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL)]
    score = 0

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    change_to = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    change_to = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    change_to = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    change_to = "RIGHT"

        direction = change_to

        if direction == "UP":    snake_pos[1] -= CELL
        if direction == "DOWN":  snake_pos[1] += CELL
        if direction == "LEFT":  snake_pos[0] -= CELL
        if direction == "RIGHT": snake_pos[0] += CELL

        snake_body.insert(0, list(snake_pos))

        if snake_pos == food_pos:
            score += 10
            FPS += 0.15 
            food_pos = [random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL)]
        else:
            snake_body.pop()

        if (
            snake_pos[0] < 0 or snake_pos[0] >= WIDTH or
            snake_pos[1] < 0 or snake_pos[1] >= HEIGHT or
            snake_pos in snake_body[1:]
        ):
            save_high_score(score)
            game_over(score)

        WIN.fill(BLACK)
        draw_snake(snake_body)
        pygame.draw.rect(WIN, RED, (food_pos[0], food_pos[1], CELL, CELL))

        score_text = font.render(f"Score: {score}", True, WHITE)
        WIN.blit(score_text, (10, 10))

        pygame.display.update()


def menu_screen():
    high = load_high_score()

    while True:
        WIN.fill(BLACK)
        title = big_font.render("🐍 SNAKE GAME", True, WHITE)
        inst = font.render("Press SPACE to Start", True, GREEN)
        high_text = font.render(f"High Score: {high}", True, RED)

        WIN.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 100))
        WIN.blit(inst, (WIDTH//2 - inst.get_width()//2, HEIGHT//2 - 10))
        WIN.blit(high_text, (WIDTH//2 - high_text.get_width()//2, HEIGHT//2 + 40))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                main_game()


def game_over(score):
    high = load_high_score()

    while True:
        WIN.fill(BLACK)
        over_text = big_font.render("GAME OVER", True, RED)
        score_text = font.render(f"Your Score: {score}", True, WHITE)
        high_text = font.render(f"High Score: {high}", True, WHITE)
        retry_text = font.render("Press SPACE to Restart", True, GREEN)

        WIN.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 80))
        WIN.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 20))
        WIN.blit(high_text, (WIDTH//2 - high_text.get_width()//2, HEIGHT//2 + 20))
        WIN.blit(retry_text, (WIDTH//2 - retry_text.get_width()//2, HEIGHT//2 + 70))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                main_game()


if __name__ == "__main__":
    menu_screen()