"""Rendering logic for the sliding puzzle game."""

import pygame
from typing import Tuple
from grid import Grid
from config import *
import random
import math


class Renderer:
    """Handles all drawing operations for the game."""
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.title_font = pygame.font.Font(None, TITLE_FONT_SIZE)
    
    def draw_background(self):
        """Draw the game background."""
        self.screen.fill(WHITE)
    
    def draw_title(self):
        """Draw the game title."""
        title_text = self.title_font.render("Asteroid Escape", True, BLACK)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title_text, title_rect)
    
    def draw_grid(self, grid: Grid):
        """Draw the 3x3 grid with tiles."""
        cell_rects = []
        asteroids = []
        spaceship_coordinates = {}

        for row in range(grid.size):
            for col in range(grid.size):
                cell_rect, asteroid, spaceship = self.get_cell_drawings(grid, row, col)
                cell_rects.append(cell_rect)
                asteroids.append(asteroid)
                if spaceship:
                    spaceship_coordinates = spaceship

        asteroids = [x for xs in asteroids for x in xs]

        for cell_rect in cell_rects:
            pygame.draw.rect(self.screen, cell_rect[0], cell_rect[1])
            pygame.draw.rect(self.screen, BORDER_COLOR, (cell_rect[1].x, cell_rect[1].y, cell_rect[1].width, cell_rect[1].height), 3)

        for asteroid in asteroids:
            self.draw_asteroid(
                self.screen,
                asteroid.get('x'),
                asteroid.get('y'),
                asteroid.get('size'),
                5,
                0 if asteroid.get('color') == "light" else 100
            )

        self.draw_spaceship(self.screen, spaceship_coordinates.get('x'), spaceship_coordinates.get('y'))

    def draw_spaceship(self, surface, x, y):
        """Draw the spaceship on the screen"""
        spaceship = pygame.image.load('../../assets/images/spaceship.png').convert_alpha()
        spaceship = pygame.transform.scale_by(spaceship,CELL_SIZE/233)

        surface.blit(spaceship, (x-((spaceship.get_width()-CELL_SIZE)/2), y))


    def draw_crater(self, surface, x, y, radius, color):
        """Draw a crater on an asteroid"""
        pygame.draw.circle(surface, color, (int(x), int(y)), radius)
        # Add highlight for depth
        highlight = tuple(min(c + 30, 255) for c in color)
        pygame.draw.circle(surface, highlight, (int(x - radius // 3), int(y - radius // 3)), radius // 3)

    def draw_asteroid(self, surface, x, y, size, num_craters, darkness=0):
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
            #self.draw_crater(surface, crater_x, crater_y, crater_size, crater_color)
    
    def get_cell_drawings(self, grid: Grid, row: int, col: int):
        """Draw a single cell in the grid."""
        x = GRID_OFFSET_X + col * CELL_SIZE
        y = GRID_OFFSET_Y + row * CELL_SIZE

        # Create cell rectangle
        cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        tile = grid.get_tile(row, col)

        if not tile:  # Empty space
            return [LIGHT_GRAY, cell_rect], [], None
        elif tile.is_starship:
            return [BLUE, cell_rect], [], {'x': x, 'y': y}
        else:
            asteroid_rects = []
            for asteroid in tile.asteroids:

                asteroid_rects.append({
                    "x": cell_rect.topleft[0] + int(asteroid.get('x') * CELL_SIZE),
                    "y": cell_rect.topleft[1] + int(asteroid.get('y') * CELL_SIZE),
                    "size": int(CELL_SIZE * asteroid.get('size')),
                    "color": asteroid.get('color')
                })

            return [BLUE, cell_rect], asteroid_rects, None

    def draw_win_message(self):
        """Draw win message when puzzle is solved."""
        win_text = self.title_font.render("CONGRATULATIONS!", True, GREEN)
        win_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        
        # Draw background for message
        bg_rect = win_rect.inflate(20, 10)
        pygame.draw.rect(self.screen, WHITE, bg_rect)
        pygame.draw.rect(self.screen, GREEN, bg_rect, 3)
        
        self.screen.blit(win_text, win_rect)
    
    def get_clicked_tile(self, mouse_pos: Tuple[int, int], grid: Grid) -> Tuple[int, int]:
        """Get the grid position of the clicked tile."""
        mouse_x, mouse_y = mouse_pos
        
        # Check if click is within the grid area
        if (GRID_OFFSET_X <= mouse_x <= GRID_OFFSET_X + GRID_SIZE * CELL_SIZE and
            GRID_OFFSET_Y <= mouse_y <= GRID_OFFSET_Y + GRID_SIZE * CELL_SIZE):
            
            col = (mouse_x - GRID_OFFSET_X) // CELL_SIZE
            row = (mouse_y - GRID_OFFSET_Y) // CELL_SIZE
            
            if 0 <= row < grid.size and 0 <= col < grid.size:
                return (row, col)
        
        return (-1, -1)  # Invalid position
