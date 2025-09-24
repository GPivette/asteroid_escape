"""Rendering logic for the sliding puzzle game."""

import pygame
from typing import Tuple
from grid import Grid
from config import *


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
        asteroids_rects = []

        for row in range(grid.size):
            for col in range(grid.size):
                cell_rect, asteroid_rects = self.get_cell_rects(grid, row, col)
                cell_rects.append(cell_rect)
                asteroids_rects.append(asteroid_rects)

        asteroids_rects = [x for xs in asteroids_rects for x in xs]

        for cell_rect in cell_rects:
            pygame.draw.rect(self.screen, cell_rect[0], cell_rect[1])

        for asteroid_rect in asteroids_rects:
            pygame.draw.rect(self.screen, asteroid_rect[0], asteroid_rect[1])
    
    def get_cell_rects(self, grid: Grid, row: int, col: int):
        """Draw a single cell in the grid."""
        x = GRID_OFFSET_X + col * CELL_SIZE
        y = GRID_OFFSET_Y + row * CELL_SIZE
        
        # Create cell rectangle
        cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)

        tile = grid.get_tile(row, col)
        
        if not tile:  # Empty space
            return [LIGHT_GRAY, cell_rect], []
        else:
            asteroid_rects = []
            for asteroid in tile.collision_coordinates:
                asteroid_x = asteroid[0] if asteroid[0] < 0 else asteroid[0] - 1
                asteroid_y = asteroid[1] if asteroid[1] < 0 else asteroid[1] - 1

                collision_rect = pygame.Rect(
                    cell_rect.center[0] + int(asteroid_x/2 * CELL_SIZE),
                    cell_rect.center[1] + int(asteroid_y/2 * CELL_SIZE),
                    CELL_SIZE / 2,
                    CELL_SIZE / 2
                )
                asteroid_rects.append([BLACK, collision_rect])

            return [BLUE, cell_rect], asteroid_rects

            # Draw number on tile
            text = self.font.render(str(tile.is_starship), True, WHITE)
            text_rect = text.get_rect(center=cell_rect.center)
            self.screen.blit(text, text_rect)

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
