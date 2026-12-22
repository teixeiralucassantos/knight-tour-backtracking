"""Knight tour covering a full board via backtracking, built from scratch."""

from .knight_tour import KnightTourError, find_knight_tour, is_valid_tour

__version__ = "0.1.0"

__all__ = ["find_knight_tour", "is_valid_tour", "KnightTourError"]
