BOARD_THEMES = [
    {
        "white": (200, 200, 200),
        "black": (91, 123, 176),
        "valid_move": ((100, 0, 0), (90, 0, 0)),
    },
    {
        "white": (200, 200, 200),
        "black": (0, 0, 0),
        "valid_move": ((100, 0, 0), (90, 0, 0)),
    },
    {
        "white": (36, 36, 36),
        "black": (10, 10, 10),
        "valid_move": ((51, 21, 21), (107, 46, 46)),
    },
]


class Theme:
    def __init__(self) -> None:
        self.current_board_theme = 0

    def change_board_theme(self):
        if self.current_board_theme == len(BOARD_THEMES) - 1:
            self.current_board_theme = 0
        else:
            self.current_board_theme += 1

    def get_board_theme(self):
        return BOARD_THEMES[self.current_board_theme]
