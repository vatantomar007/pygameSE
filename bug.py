import pygame
import random

# --- Configuration & Colors ---
TILE_SIZE = 20
MAZE_WIDTH = 19
MAZE_HEIGHT = 11
WIDTH, HEIGHT = MAZE_WIDTH * TILE_SIZE, (MAZE_HEIGHT * TILE_SIZE) + 80
FPS = 60

BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
PINK = (255, 182, 193)

def get_default_maze():
    return [
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1],
        [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,0,1],
        [1,0,0,0,0,1,0,0,0,2,0,0,0,1,0,0,0,0,1],
        [1,1,1,1,0,1,1,1,2,1,2,1,1,1,0,1,1,1,1],
        [1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,1],
        [1,0,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,0,1],
        [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    ]

class Entity:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        self.color = color
        self.direction = (0, 0)
        self.speed = 2

    def can_move(self, dx, dy, current_maze):
        hitbox = self.rect.inflate(-4, -4).move(dx * self.speed, dy * self.speed)
        for pt in [hitbox.topleft, hitbox.topright, hitbox.bottomleft, hitbox.bottomright]:
            grid_x, grid_y = pt[0] // TILE_SIZE, pt[1] // TILE_SIZE
            if 0 <= grid_y < len(current_maze) and 0 <= grid_x < len(current_maze[0]):
                if current_maze[grid_y][grid_x] == 1:
                    return False
        return True

class Ghost(Entity):
    def move(self, current_maze):
        if not self.can_move(*self.direction, current_maze) or random.randint(1, 40) == 1:
            self.direction = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
        if self.can_move(*self.direction, current_maze):
            self.rect.x += self.direction[0] * self.speed
            self.rect.y += self.direction[1] * self.speed

class Pacman(Entity):
    def move(self, next_dir, current_maze):
        if next_dir != (0, 0) and self.can_move(*next_dir, current_maze):
            if self.rect.x % TILE_SIZE == 0 and self.rect.y % TILE_SIZE == 0:
                self.direction = next_dir
        if self.can_move(*self.direction, current_maze):
            self.rect.x += self.direction[0] * self.speed
            self.rect.y += self.direction[1] * self.speed

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man: Stable CSE Edition")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24, bold=True)
    
    # Game State Variables
    def reset_game():
        return (
            Pacman(9, 5, YELLOW),
            [Ghost(1, 1, RED), Ghost(17, 9, PINK)],
            get_default_maze(),
            0,      # Score
            (0, 0), # Next Direction
            False   # Game Over
        )

    pacman, ghosts, maze, score, next_dir, game_over = reset_game()

    running = True
    while running:
        screen.fill(BLACK)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key == pygame.K_UP: next_dir = (0, -1)
                    if event.key == pygame.K_DOWN: next_dir = (0, 1)
                    if event.key == pygame.K_LEFT: next_dir = (-1, 0)
                    if event.key == pygame.K_RIGHT: next_dir = (1, 0)
                else:
                    if event.key == pygame.K_r:
                        pacman, ghosts, maze, score, next_dir, game_over = reset_game()

        if not game_over:
            pacman.move(next_dir, maze)
            for g in ghosts:
                g.move(maze)
                if pacman.rect.colliderect(g.rect):
                    game_over = True

        # Draw World
        for r_idx, row in enumerate(maze):
            for c_idx, tile in enumerate(row):
                x, y = c_idx * TILE_SIZE, r_idx * TILE_SIZE
                if tile == 1:
                    pygame.draw.rect(screen, BLUE, (x, y, TILE_SIZE, TILE_SIZE), 1)
                elif tile == 0:
                    pygame.draw.circle(screen, WHITE, (x + TILE_SIZE//2, y + TILE_SIZE//2), 2)
                    if pacman.rect.collidepoint(x + TILE_SIZE//2, y + TILE_SIZE//2):
                        maze[r_idx][c_idx] = 2
                        score += 10

        # Draw Entities
        pygame.draw.ellipse(screen, pacman.color, pacman.rect)
        for g in ghosts:
            pygame.draw.rect(screen, g.color, g.rect, border_radius=4)

        # UI
        pygame.draw.line(screen, WHITE, (0, MAZE_HEIGHT * TILE_SIZE), (WIDTH, MAZE_HEIGHT * TILE_SIZE), 3)
        score_surface = font.render(f"SCORE: {score}", True, WHITE)
        screen.blit(score_surface, (15, HEIGHT - 55))

        if game_over:
            msg = font.render("GAME OVER! Press 'R' to Restart", True, RED)
            screen.blit(msg, (WIDTH//2 - 140, HEIGHT - 30))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()