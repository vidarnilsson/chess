from assets.helpers import Color
from logic.pieces import Piece, Queen


class Board:
    def __init__(self) -> None:
        self.pieces: dict[tuple[int, int], Piece] = {
            (3, 3): Queen(
                Color.WHITE, (3, 3), self, "assets/pieces/default/white_queen.png"
            )
        }
        self.valid_moves = [(4, 4), (4, 5), (5, 4), (5, 5)]
        self.turn = Color.WHITE
        self.selected: Piece = None

    def move_piece(self, dest: tuple[int, int]):
        # if dest in self.board.valid_moves:
        old_pos = self.selected.pos
        self.pieces[dest] = self.selected
        del self.pieces[old_pos]
        self.selected = None

    def select(self, pos: tuple[int, int]):
        if pos not in self.pieces:
            return print("Empty Square")

        self.selected = self.pieces[pos]
