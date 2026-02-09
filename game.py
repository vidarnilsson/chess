import pygame

from interface.input import InputHandler
from interface.renderer import Renderer
from logic.board import Board


class Game:
    def __init__(self, sq_size) -> None:
        self.sq_size = sq_size
        self.screen = pygame.display.set_mode((sq_size * 8, sq_size * 8))
        self.clock = pygame.time.Clock()
        pygame.init()
        pygame.display.set_caption("Chess")

        self.board = Board()
        self.renderer = Renderer(self.screen, self.sq_size, self.board)
        self.input = InputHandler(self.board, self.sq_size, self.renderer)

    def render_moves(self):
        pass

    def run(self):
        while True:
            self.screen.fill((50, 50, 50))

            self.input.handle_events()
            self.renderer.render_game()

            self.clock.tick(60)
            pygame.display.flip()


Game(90).run()
