import pygame
from pygame.surface import Surface

from logic.board import Board


class Renderer:
    def __init__(self, screen: Surface, sq_size, board: Board):
        self.screen: Surface = screen
        self.sq_size = sq_size
        self.board: Board = board

    def render_squares(self):
        s = self.screen
        sq = self.sq_size
        dark = (91, 123, 176)
        white = (200, 200, 200)
        for col in range(8):
            for row in range(8):
                color = dark if (row + col) % 2 == 0 else white
                rect = (col * sq, row * sq, sq, sq)
                pygame.draw.rect(s, color, rect)

    def render_vaild_moves(self):
        s = self.screen
        red = (100, 40, 60)
        for square in self.board.valid_moves:
            rect = (
                square[0] * self.sq_size,
                square[1] * self.sq_size,
                self.sq_size,
                self.sq_size,
            )
            pygame.draw.rect(s, red, rect)

    def render_game(self):
        self.render_squares()
        self.render_vaild_moves()
