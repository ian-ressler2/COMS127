# Ian Ressler 11/19/25
# This tests Rock Paper Scissors

import pytest
from rockPaperScissors import doComputerMove, findWinner, play

def test_doComputerMove():
    move = doComputerMove()
    assert move == "rock" or move == "paper" or move == "scissors"

def test_findWinner():
    assert findWinner("rock", "rock") == "tie"
    assert findWinner("rock", "paper") == "paper"
    assert findWinner("rock", "scissors") == "rock"
    assert findWinner("paper", "rock") == "paper"
    assert findWinner("paper", "paper") == "tie"
    assert findWinner("paper", "scissors") == "scissors"
    assert findWinner("scissors", "rock") == "rock"
    assert findWinner("scissors", "paper") == "scissors"
    assert findWinner("scissors", "scissors") == "tie"

def test_play():
    result = play("rock")
    assert result == "You Win!" or result == "You Lost! The Computer Beat You" or result == "tie"