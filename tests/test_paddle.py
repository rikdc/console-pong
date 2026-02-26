import pytest
from pong.paddle import Paddle


def test_paddle_initial_position():
    paddle = Paddle(5, 10)
    assert paddle.x == 5
    assert paddle.y == 10
    assert paddle.height == Paddle.DEFAULT_HEIGHT


def test_paddle_bottom_property():
    paddle = Paddle(5, 10, height=4)
    assert paddle.bottom == 13  # y + height - 1


def test_paddle_move_up_decrements_y():
    paddle = Paddle(5, 10)
    paddle.move_up()
    assert paddle.y == 9


def test_paddle_move_up_clamped_at_min_y():
    paddle = Paddle(5, 0)
    paddle.move_up(min_y=0)
    assert paddle.y == 0  # should not go above min_y


def test_paddle_move_up_respects_custom_min_y():
    paddle = Paddle(5, 3)
    paddle.move_up(min_y=3)
    assert paddle.y == 3  # already at min_y, should not move


def test_paddle_move_down_increments_y():
    paddle = Paddle(5, 10, height=4)
    paddle.move_down(max_y=20)
    assert paddle.y == 11


def test_paddle_move_down_clamped_when_bottom_at_boundary():
    # height=4, y=16, bottom=19, max_y=20 => bottom (19) < max_y (20): can move
    paddle = Paddle(5, 16, height=4)
    paddle.move_down(max_y=20)
    assert paddle.y == 17

    # Now y=17, bottom=20, max_y=20 => bottom (20) == max_y, cannot move
    paddle.move_down(max_y=20)
    assert paddle.y == 17


def test_paddle_custom_height():
    paddle = Paddle(1, 5, height=6)
    assert paddle.height == 6
    assert paddle.bottom == 10
