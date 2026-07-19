import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with Levels & Obstacles")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 100, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 30)
clock = pygame.time.Clock()

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, GREEN, (*block, BLOCK_SIZE, BLOCK_SIZE))

def draw_food(food):
    pygame.draw.rect(screen, RED, (*food, BLOCK_SIZE, BLOCK_SIZE))

def draw_obstacles(obstacles):
    for obs in obstacles:
        pygame.draw.rect(screen, BLUE, (*obs, BLOCK_SIZE, BLOCK_SIZE))

def show_text(text, x, y):
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def generate_obstacles(level, snake, food):
    obstacles = []
    count = level + 1  # more obstacles per level

    while len(obstacles) < count:
        pos = [random.randrange(0, WIDTH, BLOCK_SIZE),
               random.randrange(0, HEIGHT, BLOCK_SIZE)]

        if pos not in snake and pos != food and pos not in obstacles:
            obstacles.append(pos)

    return obstacles

def game():
    snake = [[100, 100]]
    direction = "RIGHT"

    food = [random.randrange(0, WIDTH, BLOCK_SIZE),
            random.randrange(0, HEIGHT, BLOCK_SIZE)]

    score = 0
    level = 1
    speed = 8

    obstacles = generate_obstacles(level, snake, food)

    while True:
        screen.fill(BLACK)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        # Move
        head = snake[0].copy()
        if direction == "UP":
            head[1] -= BLOCK_SIZE
        elif direction == "DOWN":
            head[1] += BLOCK_SIZE
        elif direction == "LEFT":
            head[0] -= BLOCK_SIZE
        elif direction == "RIGHT":
            head[0] += BLOCK_SIZE

        # Wall collision
        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
            break

        # Self collision
        if head in snake:
            break

        # Obstacle collision
        if head in obstacles:
            break

        snake.insert(0, head)

        # Food
        if head == food:
            score += 1
            food = [random.randrange(0, WIDTH, BLOCK_SIZE),
                    random.randrange(0, HEIGHT, BLOCK_SIZE)]
        else:
            snake.pop()

        # Level logic
        new_level = min(5, score // 5 + 1)
        if new_level != level:
            level = new_level
            obstacles = generate_obstacles(level, snake, food)

        speed = 8 + (level - 1) * 3

        # Draw
        draw_snake(snake)
        draw_food(food)
        draw_obstacles(obstacles)

        show_text(f"Score: {score}", 10, 10)
        show_text(f"Level: {level}", 10, 40)

        pygame.display.flip()
        clock.tick(speed)

    # Game Over
    screen.fill(BLACK)
    show_text("GAME OVER", WIDTH//2 - 70, HEIGHT//2 - 20)
    show_text(f"Score: {score}", WIDTH//2 - 60, HEIGHT//2 + 20)
    pygame.display.flip()
    pygame.time.wait(3000)

    pygame.quit()
    sys.exit()

game()