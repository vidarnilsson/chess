from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from assets.helpers import Color

if TYPE_CHECKING:
    from logic.board import Board


class Piece(ABC):
    def __init__(self, color: Color, pos: tuple[int, int], board: Board):
        self.color: Color = color
        self.pos: tuple[int, int] = pos
        self.board: Board = board
        self.selected: bool = False

    @abstractmethod
    def get_valid_moves(self) -> list[tuple[int, int]]:
        pass

    def move(self, dest: tuple[int, int]):
        if dest in self.board.valid_moves:
            self.pos = dest
