from piece import Piece

from assets.helpers import Color
from logic.board import Board


class Bishop(Piece):
    def __init__(self, color: Color, pos: tuple[int, int], board: Board):
        super().__init__(color, pos, board)

    def get_valid_moves(self) -> list[tuple[int, int]]:
        return []
