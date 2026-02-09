import pygame


class InputHandler:
    def __init__(self, board, sq_size, renderer) -> None:
        self.board = board
        self.sq_size = sq_size
        self.renderer = renderer

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # left click
                    pos = pygame.mouse.get_pos()
                    print(pos[0] // self.sq_size, pos[1] // self.sq_size)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    self.renderer.theme.change_board_theme()
