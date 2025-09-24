import pygame
from pygame.locals import *

pygame.init()

# --- CONFIG ---
GRID_SIZE = 3
CELL_SIZE = 100
SCREEN_WIDTH = GRID_SIZE * CELL_SIZE
SCREEN_HEIGHT = GRID_SIZE * CELL_SIZE
LINE_WIDTH = 6

# --- COLORS ---
PINK = (255, 182, 193)
RED = (222, 93, 131)
DARKPINK = (220, 20, 60)
BG_COLOR = (255, 255, 200)
GRID_COLOR = (50, 50, 50)

# --- SETUP ---
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tic Tac Toe")
font = pygame.font.SysFont(None, 40)

again_rect = Rect(SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2, 160, 50)

# --- GAME STATE ---
def reset_game():
    return [[0] * GRID_SIZE for _ in range(GRID_SIZE)], 1, 0, False, False

markers, player, winner, game_over, draw = reset_game()


# --- DRAWING FUNCTIONS ---
def draw_grid():
    screen.fill(BG_COLOR)
    for x in range(1, GRID_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, x * CELL_SIZE),
                         (SCREEN_WIDTH, x * CELL_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, GRID_COLOR, (x * CELL_SIZE, 0),
                         (x * CELL_SIZE, SCREEN_HEIGHT), LINE_WIDTH)


def draw_markers():
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if markers[row][col] == 1:  # Player 1 (X)
                pygame.draw.line(screen, PINK,
                                 (col * CELL_SIZE + 15, row * CELL_SIZE + 15),
                                 (col * CELL_SIZE + CELL_SIZE - 15, row * CELL_SIZE + CELL_SIZE - 15),
                                 LINE_WIDTH)
                pygame.draw.line(screen, PINK,
                                 (col * CELL_SIZE + 15, row * CELL_SIZE + CELL_SIZE - 15),
                                 (col * CELL_SIZE + CELL_SIZE - 15, row * CELL_SIZE + 15),
                                 LINE_WIDTH)
            elif markers[row][col] == -1:  # Player 2 (O)
                pygame.draw.circle(screen, RED,
                                   (col * CELL_SIZE + CELL_SIZE // 2, row * CELL_SIZE + CELL_SIZE // 2),
                                   CELL_SIZE // 2 - 12, LINE_WIDTH)


def draw_winner_text():
    win_text = f"Player {winner} wins!"
    win_img = font.render(win_text, True, DARKPINK)
    pygame.draw.rect(screen, PINK, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 60, 200, 50))
    screen.blit(win_img, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 50))

    again_img = font.render("Play again?", True, DARKPINK)
    pygame.draw.rect(screen, PINK, again_rect)
    screen.blit(again_img, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 + 10))


def draw_draw_text():
    draw_img = font.render("It's a draw!", True, DARKPINK)
    pygame.draw.rect(screen, PINK, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 60, 200, 50))
    screen.blit(draw_img, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 50))

    again_img = font.render("Play again?", True, DARKPINK)
    pygame.draw.rect(screen, PINK, again_rect)
    screen.blit(again_img, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 + 10))


# --- GAME LOGIC ---
def check_winner():
    global winner, game_over
    lines = []

    # Rows and Columns
    lines.extend(markers)  # rows
    lines.extend([[markers[r][c] for r in range(GRID_SIZE)] for c in range(GRID_SIZE)])  # columns

    # Diagonals
    lines.append([markers[i][i] for i in range(GRID_SIZE)])
    lines.append([markers[i][GRID_SIZE - 1 - i] for i in range(GRID_SIZE)])

    for line in lines:
        if sum(line) == GRID_SIZE:
            winner, game_over = 1, True
        elif sum(line) == -GRID_SIZE:
            winner, game_over = 2, True


def check_draw():
    global draw, game_over
    if all(all(cell != 0 for cell in row) for row in markers) and not game_over:
        draw, game_over = True, True


# --- MAIN LOOP ---
clicked = False
run = True
while run:
    draw_grid()
    draw_markers()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if not game_over:
            if event.type == pygame.MOUSEBUTTONDOWN and not clicked:
                clicked = True
            if event.type == pygame.MOUSEBUTTONUP and clicked:
                clicked = False
                pos = pygame.mouse.get_pos()
                cell_x = pos[0] // CELL_SIZE
                cell_y = pos[1] // CELL_SIZE

                if markers[cell_y][cell_x] == 0:
                    markers[cell_y][cell_x] = player
                    player *= -1
                    check_winner()
                    check_draw()

        else:  # Game over: check if user clicks play again
            if event.type == pygame.MOUSEBUTTONDOWN and not clicked:
                clicked = True
            if event.type == pygame.MOUSEBUTTONUP and clicked:
                clicked = False
                pos = pygame.mouse.get_pos()
                if again_rect.collidepoint(pos):
                    markers, player, winner, game_over, draw = reset_game()

    if game_over:
        if draw:
            draw_draw_text()
        else:
            draw_winner_text()

    pygame.display.update()

pygame.quit()
