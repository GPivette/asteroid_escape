from typing import List, Optional


class Tile:
    def __init__(self, collision_coordinates, grid_coordinates, asteroids, is_starship):
        self.collision_coordinates : List[Optional[List[int]]] = collision_coordinates
        self.grid_coordinates : List[int] = grid_coordinates
        self.asteroids : List = asteroids
        self.is_starship : bool = is_starship

