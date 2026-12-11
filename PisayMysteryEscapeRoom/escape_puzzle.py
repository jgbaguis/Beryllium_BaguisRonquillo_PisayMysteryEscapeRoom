# STEP 4
from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    # B: CREATE THE CONSTRUCTOR
    def __init__(self, puzzle_name, answer):
        self.__puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0
        self.name = puzzle_name
        self.incorrect_attempts = 0

    # C: CREATE REQUIRED METHODS
    def get_status(self):
        return self.__solved

    def get_attempts(self):
        return self.__attempts

    def is_correct(self, user_answer):
        if user_answer == self.__answer:
            return True
        else:
            return False

    def mark_solved(self):
        self.__solved = True

    def record_attempt(self):
        if self.__attempts < 3:
            self.__attempts += 1
            self.incorrect_attempts = self.__attempts

    def is_locked_out(self):
        return self.__attempts >= 3 and not self.__solved

    # D: CREATE TWO ABSTRACT METHODS
    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass