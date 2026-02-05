from assets.helpers import Color
from logic.pieces import Piece, Queen


class Board:
    def __init__(self) -> None:
        self.board = [[0] * 8 for _ in range(8)]
        self.valid_moves = []
        self.turn = Color.WHITE
