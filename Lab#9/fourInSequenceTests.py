# Ian Ressler 11/19/25
# This checks four in a sequence

import pytest
from fourInSequence import createBoard, dropPieceIntoBoard, checkAdjacent, checkForNextMoveWin, checkDraw, checkWinner

def test_checkAdjacent_true():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 0, 1)
    dropPieceIntoBoard(board, 1, 1)
    col = checkAdjacent(board, 1)
    assert 0 <= col <= 6

def test_checkAdjacent_false():
    board = createBoard(7, 6)
    assert checkAdjacent(board, 1) == -1

def test_checkForNextMoveWin():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 0, 1)
    dropPieceIntoBoard(board, 1, 1)
    dropPieceIntoBoard(board, 2, 1)
    assert checkForNextMoveWin(board, 1) == 3

def test_checkForNextMoveWinNo():
    board = createBoard(7, 6)
    assert checkForNextMoveWin(board, 1) == -1

def test_checkDraw_false():
    board = createBoard(7, 6)
    assert checkDraw(board) is False

def test_checkDraw_true():
    board = createBoard(7, 6)
    for col in range(7):
        for _ in range(6):
            dropPieceIntoBoard(board, col, 1)
    assert checkDraw(board) is True

def test_checkWinner_horizontal():
    board = createBoard(7, 6)
    for col in range(4):
        dropPieceIntoBoard(board, col, 1)
    assert checkWinner(board, 1) is True

def test_checkWinner_vertical():
    board = createBoard(7, 6)
    for _ in range(4):
        dropPieceIntoBoard(board, 0, 1)
    assert checkWinner(board, 1) is True

def test_checkWinner_diagonal_positive():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 0, 1)
    dropPieceIntoBoard(board, 1, 2)
    dropPieceIntoBoard(board, 1, 1)
    dropPieceIntoBoard(board, 2, 2)
    dropPieceIntoBoard(board, 2, 2)
    dropPieceIntoBoard(board, 2, 1)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 2)
    dropPieceIntoBoard(board, 3, 1)
    assert checkWinner(board, 1) is True

def test_checkWinner_diagonal_negative():
    board = createBoard(7, 6)
    dropPieceIntoBoard(board, 3, 1)
    dropPieceIntoBoard(board, 2, 2)
    dropPieceIntoBoard(board, 2, 1)
    dropPieceIntoBoard(board, 1, 2)
    dropPieceIntoBoard(board, 1, 2)
    dropPieceIntoBoard(board, 1, 1)
    dropPieceIntoBoard(board, 0, 2)
    dropPieceIntoBoard(board, 0, 2)
    dropPieceIntoBoard(board, 0, 2)
    dropPieceIntoBoard(board, 0, 1)
    assert checkWinner(board, 1) is True