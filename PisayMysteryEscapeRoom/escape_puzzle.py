import ABC; import abstractmethod

class EscapePuzzle(ABC):
    # B: CREATE THE CONSTRUCTOR
    def __init__(self, puzzle_name, answer):
        self.__puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0

    # C: CREATE REQUIRED METHODS
    def get_status(self):
        return self.__solved

    def get_attempts(self):
        return self.__attempts

    def is_correct(self, user_answer):
        pass

    def mark_solved(self):
        self.__solved = True

    def record_attempt(self):
        if self.__attempts <= 3:
            self.__attempts += 1

    def is_locked_out(self):
        if self.__attempts == 3 and self.__solved == False:
            return self.__solved == True
