"""Entry point for the console Pong game."""
import curses
import time

from .game import Game
from .renderer import CursesRenderer

TICK_SECONDS = 0.05  # ~20 fps


def run(stdscr: "curses._CursesWindow") -> None:
    h, w = stdscr.getmaxyx()
    game = Game(width=w, height=h)
    renderer = CursesRenderer(stdscr, game)

    while True:
        renderer.render()

        key = stdscr.getch()

        if key in (ord("q"), ord("Q")):
            break

        if game.game_over:
            if key in (ord("r"), ord("R")):
                game.reset()
        else:
            # Player 1 – left paddle
            if key in (ord("w"), ord("W")):
                game.move_left_paddle_up()
            elif key in (ord("s"), ord("S")):
                game.move_left_paddle_down()

            # Player 2 – right paddle
            if key == curses.KEY_UP:
                game.move_right_paddle_up()
            elif key == curses.KEY_DOWN:
                game.move_right_paddle_down()

            game.update()

        time.sleep(TICK_SECONDS)


def main() -> None:
    curses.wrapper(run)


if __name__ == "__main__":
    main()
