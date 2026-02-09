from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

import pygame

from assets.helpers import SQ_SIZE, Color

if TYPE_CHECKING:
    from logic.board import Board


class Piece(ABC):
    def __init__(self, color: Color, pos: tuple[int, int], board: Board, img: str):
        self.color: Color = color
        self.pos: tuple[int, int] = pos
        self.board: Board = board
        self.img = self.load_image(img)
        self.selected: bool = False

    @abstractmethod
    def get_valid_moves(self) -> list[tuple[int, int]]:
        pass

    def load_image(self, img):
        img = pygame.image.load(img).convert_alpha()
        return pygame.transform.smoothscale(img, (SQ_SIZE, SQ_SIZE))
