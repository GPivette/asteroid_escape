from typing import List, Optional, Tuple


class Tile:
    def __init__(self, collision_coordinates, grid_coordinates, is_starship):
        self.collision_coordinates : List[Optional[List[int]]] = collision_coordinates
        self.grid_coordinates : List[int] = grid_coordinates
        self.is_starship : bool = is_starship

