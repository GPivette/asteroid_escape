"""Grid logic for the sliding puzzle game."""

import random
from typing import List, Tuple, Optional
import os, json

from pygame.cursors import tri_left

from tile import Tile


class Grid:
    """Manages the 3x3 grid state and movement logic."""
    
    def __init__(self, size: int = 3):
        self.size = size
        self.start_grid = self.get_start_grid()
        self.tiles = self.get_tiles()

    def get_start_grid(self):
        path_to_json = '../../assets/start_grids/'
        json_filename = 'map1.json'
        with open(path_to_json + json_filename) as json_file:
            start_grid = json.load(json_file)

        self.empty_pos = start_grid.get('empty_pos')

        return start_grid.get('tiles')

    def get_tiles(self):
        tiles = []

        path_to_json = '../../assets/tiles/'
        json_files_names = [filename for filename in os.listdir(path_to_json)]
        for json_filename in json_files_names:
            with open(path_to_json + json_filename) as json_file:
                tile_parameters = json.load(json_file)

            tiles.append(Tile(
                collision_coordinates=tile_parameters.get('collision_coordinates'),
                grid_coordinates=self.start_grid.get(json_filename.replace('.json', '')),
                asteroids=tile_parameters.get('asteroids'),
                is_starship=tile_parameters.get('is_starship')
            ))

        return tiles

    
    def get_tile(self, row: int, col: int) -> Tile:
        """Get the value at the specified position."""
        return next((tile for tile in self.tiles if tile.grid_coordinates == [row, col]), None)

    def is_empty(self, row: int, col: int) -> bool:
        """Check if the specified position is empty."""
        return not self.get_tile(row, col)
    
    def get_neighbors(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Get valid neighboring positions."""
        neighbors = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < self.size and 0 <= new_col < self.size:
                neighbors.append((new_row, new_col))
        
        return neighbors


    def get_empty_neighbor(self, row: int, col: int) -> Optional[Tuple[int, int]]:
        """Check if a tile can move (i.e., has an empty neighbor)."""
        if self.is_empty(row, col):
            return None

        neighbors = self.get_neighbors(row, col)
        return next((neighbor for neighbor in neighbors if self.is_empty(neighbor[0], neighbor[1])), None)


    def can_move_tile(self, row: int, col: int) -> bool:
        """Check if a tile can move (i.e., has an empty neighbor)."""
        empty_neighbor = self.get_empty_neighbor(row, col)
        if not empty_neighbor:
            return False

        # TODO: check if tile can move to empty_neighbor

        return True
    
    def move_tile(self, row: int, col: int) -> bool:
        """Move a tile to an adjacent empty space if possible."""
        if not self.can_move_tile(row, col):
            print('cant move')
            return False
        
        # Find the empty neighbor
        neighbors = self.get_neighbors(row, col)
        for nr, nc in neighbors:
            if self.is_empty(nr, nc):
                # Swap tile with empty space
                tile = self.get_tile(row, col)
                tile.grid_coordinates = [nr, nc]
                self.empty_pos = (row, col)
                return True
        
        return False
    
    def is_solved(self) -> bool:
        """Check if the puzzle is in the solved state."""
        return False
    
    def reset(self):
        """Reset the grid to solved state and shuffle."""
        self.tiles = self._create_solved_grid()
        self.empty_pos = (self.size - 1, self.size - 1)
        self.shuffle()
