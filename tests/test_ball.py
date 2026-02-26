import pytest
from pong.ball import Ball


def test_ball_initial_position():
    ball = Ball(10, 5, 1, 1)
    assert ball.x == 10.0
    assert ball.y == 5.0
    assert ball.dx == 1.0
    assert ball.dy == 1.0


def test_ball_move_positive_velocity():
    ball = Ball(10, 5, 1, 1)
    ball.move()
    assert ball.x == 11.0
    assert ball.y == 6.0


def test_ball_move_negative_velocity():
    ball = Ball(10, 5, -1, -1)
    ball.move()
    assert ball.x == 9.0
    assert ball.y == 4.0


def test_ball_bounce_vertical_reverses_dy():
    ball = Ball(10, 5, 1, 1)
    ball.bounce_vertical()
    assert ball.dy == -1.0
    ball.bounce_vertical()
    assert ball.dy == 1.0


def test_ball_bounce_horizontal_reverses_dx():
    ball = Ball(10, 5, 1, 1)
    ball.bounce_horizontal()
    assert ball.dx == -1.0
    ball.bounce_horizontal()
    assert ball.dx == 1.0


def test_ball_move_multiple_steps():
    ball = Ball(0, 0, 2, 3)
    ball.move()
    assert ball.x == 2.0
    assert ball.y == 3.0
    ball.move()
    assert ball.x == 4.0
    assert ball.y == 6.0
