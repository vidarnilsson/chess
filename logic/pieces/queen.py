from __future__ import annotations

from typing import TYPE_CHECKING

from assets.helpers import Color
from logic.pieces.piece import Piece

if TYPE_CHECKING:
    from logic.board import Board


class Queen(Piece):
    def __init__(self, color: Color, pos: tuple[int, int], board: Board, img: str):
        super().__init__(color, pos, board, img)

    def get_valid_moves(self) -> list[tuple[int, int]]:
        return super().get_valid_moves()
