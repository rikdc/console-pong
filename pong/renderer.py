"""Curses-based renderer for the Pong game."""
import curses

from .game import Game


class CursesRenderer:
    """Draws the game state onto a curses window."""

    def __init__(self, stdscr: "curses._CursesWindow", game: Game) -> None:
        self.stdscr = stdscr
        self.game = game
        curses.curs_set(0)
        self.stdscr.nodelay(True)
        curses.noecho()
        curses.cbreak()

    def render(self) -> None:
        self.stdscr.erase()
        g = self.game
        h, w = g.height, g.width

        self._draw_borders(h, w)
        self._draw_centre_line(h, w)
        self._draw_scores(h, w)
        self._draw_paddle(g.left_paddle)
        self._draw_paddle(g.right_paddle)
        self._draw_ball()
        self._draw_status(h, w)

        self.stdscr.refresh()

    # ------------------------------------------------------------------

    def _draw_borders(self, h: int, w: int) -> None:
        for x in range(w):
            self._addch(0, x, "-")
            self._addch(h - 1, x, "-")
        for y in range(h):
            self._addch(y, 0, "|")
            self._addch(y, w - 1, "|")

    def _draw_centre_line(self, h: int, w: int) -> None:
        cx = w // 2
        for y in range(1, h - 1):
            if y % 2 == 0:
                self._addch(y, cx, ":")

    def _draw_scores(self, h: int, w: int) -> None:
        score = f"{self.game.left_score}  {self.game.right_score}"
        x = w // 2 - len(score) // 2
        self._addstr(1, x, score)

    def _draw_paddle(self, paddle) -> None:
        for i in range(paddle.height):
            self._addch(paddle.y + i, paddle.x, "|")

    def _draw_ball(self) -> None:
        self._addch(int(self.game.ball.y), int(self.game.ball.x), "O")

    def _draw_status(self, h: int, w: int) -> None:
        if self.game.game_over:
            msg = f"{self.game.winner} wins!  Press R to restart or Q to quit"
        else:
            msg = "P1: W/S   P2: UP/DOWN   Q: Quit"
        x = max(0, w // 2 - len(msg) // 2)
        self._addstr(h - 1, x, msg)

    # ------------------------------------------------------------------

    def _addch(self, y: int, x: int, ch: str) -> None:
        try:
            self.stdscr.addch(y, x, ch)
        except curses.error:
            pass

    def _addstr(self, y: int, x: int, s: str) -> None:
        try:
            self.stdscr.addstr(y, x, s)
        except curses.error:
            pass
