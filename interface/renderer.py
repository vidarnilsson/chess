import pygame
from pygame.surface import Surface

from interface.theme import Theme
from logic.board import Board
from logic.pieces import Piece, Queen


class Renderer:
    def __init__(self, screen: Surface, sq_size, board: Board):
        self.screen: Surface = screen
        self.sq_size = sq_size
        self.board: Board = board
        self.theme: Theme = Theme()

    def render_squares(self, theme):
        s = self.screen
        sq = self.sq_size

        black = theme["black"]
        white = theme["white"]
        for row in range(8):
            for col in range(8):
                color = black if (row + col) % 2 == 0 else white
                rect = (col * sq, row * sq, sq, sq)
                pygame.draw.rect(s, color, rect)

    def render_vaild_moves(self, theme):
        s = self.screen
        for square in self.board.valid_moves:
            rect = (
                square[0] * self.sq_size,
                square[1] * self.sq_size,
                self.sq_size,
                self.sq_size,
            )
            color = theme["valid_move"][sum(square) % 2]
            pygame.draw.rect(s, color, rect)

    def render_pieces(self):
        for pos, piece in self.board.pieces.items():
            row, col = pos
            x = row * self.sq_size
            y = col * self.sq_size
            self.screen.blit(piece.img, (x, y))

    def render_game(self):
        theme = self.theme.get_board_theme()

        self.render_squares(theme)
        self.render_vaild_moves(theme)
        self.render_pieces()
