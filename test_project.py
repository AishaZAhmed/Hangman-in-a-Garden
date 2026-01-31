
import pytest
from word import words
from project import get_word
from project import play
from project import show_hangman

def test_get_word():
    #test if a function returns a word in lower case
    result = get_word()
    assert result.islower()

def test_play():
    #test different game scenarios, like when you put "apple", and guess a, does that work?
    word = play("apple")
    assert "a" in word["guessed_letters"]

def test_show_hangman():
    #test if string is displayed
    assert isinstance(show_hangman(6), str)
