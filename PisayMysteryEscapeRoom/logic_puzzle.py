# STEP 6
from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    # A: CREATE THE CONSTRUCTOR
    def __init__(self, puzzle_name="Logic Puzzle", answer=15):
        super().__init__(puzzle_name, answer)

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
            try:
                user_answer = int(str(user_answer).strip())
            except (TypeError, ValueError):
                self.record_attempt()
                return False
            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
