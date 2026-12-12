import pygame
import random
from collections import deque

pygame.init()

WIDTH = 800
HEIGHT = 600
CELL_SIZE = 20

COLS = WIDTH // CELL_SIZE
ROWS = HEIGHT // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with Levels")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 42)

BLACK = (20, 20, 20)
GREEN = (0, 220, 80)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)


def random_position(occupied):
    free_positions = [
        (x, y)
        for x in range(COLS)
        for y in range(ROWS)
        if (x, y) not in occupied
    ]

    if not free_positions:
        return None

    return random.choice(free_positions)


def create_obstacles(level, snake):
    obstacles = set()

    head_x, head_y = snake[0]

    safe_area = {
        (head_x + dx, head_y + dy)
        for dx in range(-4, 5)
        for dy in range(-4, 5)
    }

    occupied = set(snake) | safe_area

    free_positions = [
        (x, y)
        for x in range(COLS)
        for y in range(ROWS)
        if (x, y) not in occupied
    ]

    obstacle_count = min((level - 1) * 4, len(free_positions))

    if obstacle_count > 0:
        obstacles = set(
            random.sample(free_positions, obstacle_count)
        )

    return obstacles


def draw_cell(position, colour):
    x, y = position

    pygame.draw.rect(
        screen,
        colour,
        (
            x * CELL_SIZE + 2,
            y * CELL_SIZE + 2,
            CELL_SIZE - 4,
            CELL_SIZE - 4
        )
    )


def reset_game():
    snake = deque([(10, 15), (9, 15), (8, 15)])
    direction = (1, 0)
    obstacles = set()
    food = random_position(set(snake))
    score = 0
    level = 1
    game_over = False

    return snake, direction, food, obstacles, score, level, game_over


snake, direction, food, obstacles, score, level, game_over = reset_game()
next_direction = direction
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if game_over and event.key == pygame.K_r:
                snake, direction, food, obstacles, score, level, game_over = reset_game()
                next_direction = direction

            
            if event.key == pygame.K_UP and next_direction != (0, 1):
                next_direction = (0, -1)

            elif event.key == pygame.K_DOWN and next_direction != (0, -1):
                next_direction = (0, 1)

            elif event.key == pygame.K_LEFT and next_direction != (1, 0):
                next_direction = (-1, 0)

            elif event.key == pygame.K_RIGHT and next_direction != (-1, 0):
                next_direction = (1, 0)

    if not game_over and food is not None:

        direction = next_direction

        head_x, head_y = snake[0]

        new_head = (
            head_x + direction[0],
            head_y + direction[1]
        )

        eating_food = new_head == food

        if eating_food:
            body = set(snake)
        else:
            body = set(list(snake)[:-1])

        if (
            new_head[0] < 0
            or new_head[0] >= COLS
            or new_head[1] < 0
            or new_head[1] >= ROWS
            or new_head in body
            or new_head in obstacles
        ):
            game_over = True

        else:

            snake.appendleft(new_head)

            if eating_food:
                score += 1

                new_level = score // 5 + 1

                if new_level != level:
                    level = new_level
                    obstacles = create_obstacles(level, snake)

                
                food = random_position(set(snake) | obstacles)

            else:
                
                snake.pop()

    
    screen.fill(BLACK)

    
    for obstacle in obstacles:
        draw_cell(obstacle, GRAY)

    
    for segment in snake:
        draw_cell(segment, GREEN)

    
    if food is not None:
        draw_cell(food, RED)

    
    score_text = font.render(
        f"Score: {score}   Level: {level}",
        True,
        WHITE
    )
    screen.blit(score_text, (10, 10))

    
    if game_over:
        title = big_font.render("GAME OVER", True, RED)
        restart = font.render("Press R to Restart", True, WHITE)

        screen.blit(
            title,
            title.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 - 25)
            )
        )

        screen.blit(
            restart,
            restart.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 25)
            )
        )

    
    pygame.display.flip()
    clock.tick(8 + (level - 1) * 2)

pygame.quit()
