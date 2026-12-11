from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self, puzzle_name="Final Security Lock", answer="5152"):
        super().__init__(puzzle_name, answer)


    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded")
        print(" message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False    

        nospace_answer = user_answer.strip()

        if len(nospace_answer) != 4 or not nospace_answer.isdigit():
            self.record_attempt()
            return False
        
        
        if self.is_correct(nospace_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False