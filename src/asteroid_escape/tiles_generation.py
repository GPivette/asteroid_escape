import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Constants
TILE_SIZE = 200
GRID_SIZE = 1
COL_MARGIN = 200
ROW_MARGIN = 100
WINDOW_SIZE = TILE_SIZE * GRID_SIZE + 2 * COL_MARGIN
BG_COLOR = (30, 35, 75)
BORDER_COLOR = (100, 140, 180)
STAR_COLOR = (255, 255, 255)

# Initialize display
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE + 200))
pygame.display.set_caption("Space Tile Generator")


def draw_crater(surface, x, y, radius, color):
    """Draw a crater on an asteroid"""
    pygame.draw.circle(surface, color, (int(x), int(y)), radius)
    # Add highlight for depth
    highlight = tuple(min(c + 30, 255) for c in color)
    pygame.draw.circle(surface, highlight, (int(x - radius // 3), int(y - radius // 3)), radius // 3)


def draw_asteroid(surface, x, y, size, num_craters, darkness=0):
    """Draw an asteroid with craters"""
    base_color = (180 - darkness, 180 - darkness, 180 - darkness)
    crater_color = (120 - darkness, 120 - darkness, 120 - darkness)

    # Draw main asteroid body
    pygame.draw.circle(surface, base_color, (int(x), int(y)), size)

    # Draw craters
    for _ in range(num_craters):
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(0, size * 0.6)
        crater_x = x + distance * math.cos(angle)
        crater_y = y + distance * math.sin(angle)
        crater_size = random.randint(size // 8, size // 4)
        draw_crater(surface, crater_x, crater_y, crater_size, crater_color)

def draw_tile_border(surface, x, y, width, height):
    """Draw tile border"""
    pygame.draw.rect(surface, BORDER_COLOR, (x, y, width, height), 3)


def generate_tile_1(surface, x, y):
    """Top-left: 1 medium white asteroid (top), 1 small dark asteroid (bottom-left)"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + int(TILE_SIZE * 0.7), y + int(TILE_SIZE * 0.3), int(TILE_SIZE * 0.23), 5, 0)  # white
    draw_asteroid(surface, x + int(TILE_SIZE * 0.3), y + int(TILE_SIZE * 0.7), int(TILE_SIZE * 0.23), 4, 60)  # dark


def generate_tile_2(surface, x, y):
    """Top-middle: 1 medium white asteroid (top), 1 star (bottom)"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + TILE_SIZE // 3, 50, 5, 0)


def generate_tile_3(surface, x, y):
    """Top-right: 1 medium dark asteroid (top), 1 medium white asteroid (middle), 1 star (right)"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + TILE_SIZE // 4, 45, 4, 40)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + 2 * TILE_SIZE // 3, 40, 4, 0)


def generate_tile_4(surface, x, y):
    """Middle-left: 1 large white asteroid with big craters"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + TILE_SIZE // 2, 80, 6, 0)


def generate_tile_5(surface, x, y):
    """Middle-middle: 1 small asteroid (bottom), 1 star (top)"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + 2 * TILE_SIZE // 3, 35, 4, 20)


def generate_tile_6(surface, x, y):
    """Middle-right: 1 medium dark asteroid (top-right), 1 star (bottom-right)"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + 2 * TILE_SIZE // 3, y + TILE_SIZE // 3, 45, 5, 40)


def generate_tile_7(surface, x, y):
    """Bottom-left: 1 large darker asteroid, 2 stars"""
    draw_tile_border(surface, x, y, TILE_SIZE, TILE_SIZE)
    draw_asteroid(surface, x + TILE_SIZE // 2, y + 2 * TILE_SIZE // 3, 75, 6, 30)


def draw_spaceship(surface, x, y):
    """Draw a spaceship similar to the one in the image"""
    # Main body (white)
    body_points = [
        (x, y - 60),  # top
        (x - 50, y + 40),  # bottom left
        (x, y + 20),  # bottom center
        (x + 50, y + 40),  # bottom right
    ]
    pygame.draw.polygon(surface, (220, 220, 220), body_points)

    # Cockpit window (light blue)
    pygame.draw.polygon(surface, (150, 200, 230), [
        (x, y - 40), (x - 30, y + 10), (x, y), (x + 30, y + 10)
    ])

    # Wings (yellow)
    # Left wing
    pygame.draw.polygon(surface, (255, 200, 50), [
        (x - 50, y + 40), (x - 80, y - 10), (x - 60, y + 20)
    ])
    # Right wing
    pygame.draw.polygon(surface, (255, 200, 50), [
        (x + 50, y + 40), (x + 80, y - 10), (x + 60, y + 20)
    ])

    # Engine (red)
    pygame.draw.polygon(surface, (220, 50, 50), [
        (x - 20, y + 20), (x + 20, y + 20), (x + 15, y + 50), (x - 15, y + 50)
    ])
    pygame.draw.polygon(surface, (255, 180, 50), [
        (x - 15, y + 50), (x + 15, y + 50), (x, y + 70)
    ])

    # Thrusters (red circles)
    pygame.draw.circle(surface, (200, 50, 50), (x - 65, y + 30), 8)
    pygame.draw.circle(surface, (200, 50, 50), (x + 65, y + 30), 8)
    pygame.draw.circle(surface, (200, 50, 50), (x - 45, y + 35), 6)
    pygame.draw.circle(surface, (200, 50, 50), (x + 45, y + 35), 6)

    # Detail lines
    pygame.draw.line(surface, (180, 180, 180), (x - 40, y), (x + 40, y), 2)


def generate_spaceship_tile(surface, x, y):
    """Bottom tiles: spaceship with arrow"""
    draw_tile_border(surface, x, y, TILE_SIZE * 2, TILE_SIZE)

    # Draw spaceship below
    draw_spaceship(surface, x, y)


# Main function
def main():
    running = True
    clock = pygame.time.Clock()

    # Set random seed for consistency
    random.seed(42)

    # Draw background
    screen.fill(BG_COLOR)

    tile_size = 240
    asteroid_center = {172,72}
    asteroid_border = {226,72}

    # Generate all 8 tiles
    tiles = [
        generate_tile_1,
        # generate_tile_2,
        # generate_tile_3,
        # generate_tile_4,
        # generate_tile_5,
        # generate_tile_6,
        # generate_tile_7
    ]

    for i, tile_func in enumerate(tiles):
        row = i // 3
        col = i % 3
        tile_func(screen, col * TILE_SIZE + COL_MARGIN, row * TILE_SIZE + ROW_MARGIN)

    # Generate spaceship tile
    generate_spaceship_tile(screen, TILE_SIZE // 2, WINDOW_SIZE)

    pygame.display.flip()

    # Main loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    # Save screenshot
                    pygame.image.save(screen, "space_tiles.png")
                    print("Saved as space_tiles.png")

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()