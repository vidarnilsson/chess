import pygame


class InputHandler:
    def __init__(self, board, sq_size) -> None:
        self.board = board
        self.sq_size = sq_size

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # left click
                    pass
