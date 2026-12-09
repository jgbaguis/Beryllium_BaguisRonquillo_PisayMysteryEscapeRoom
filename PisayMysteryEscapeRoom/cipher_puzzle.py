# STEP 5
from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    # A: CREATE THE CONSTRUCTOR
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self._EscapePuzzle__puzzle_name = "Cipher Puzzle"
        self._EscapePuzzle__answer = "PISAY"

    # B: OVERRIDE display_puzzle(self)
    def display_puzzle(self):
        print(f"===== CIPHER TERMINAL =====")
        print(f"\nDecode the encrypted message:\nQJTBZ")
        print(f"\nHint: Move each letter one position\nbackward in the alphabet.")

    # C: OVERRIDE check_answer(self, user_answer)
    def check_answer(self, user_answer):
        if self._EscapePuzzle__solved == False:
            user_answer = user_answer.upper().strip(" ")
            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False


                