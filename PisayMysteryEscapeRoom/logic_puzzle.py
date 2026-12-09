# STEP 6
from PisayMysteryEscapeRoom.escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    # A: CREATE THE CONSTRUCTOR
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self._EscapePuzzle__puzzle_name = "Logic Puzzle"
        self._EscapePuzzle__answer = 15

    # B: OVERRIDE display_puzzle(self)
    def display_puzzle(self):
        print(f"===== LOGIC CONSOLE =====")
        print(f"\nA security code is multiplied by 3,\n")
        print(f"then increased by 12.")
        print(f"The result is 57.")
        print(f"\nWhat is the original security code?")

    # C: OVERRIDE check_answer(self, user_answer)
    def check_answer(self, user_answer):
        if self._EscapePuzzle__solved == False:
            user_answer = int(user_answer.strip(" "))
            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
