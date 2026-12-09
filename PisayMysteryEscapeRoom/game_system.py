#imports the classes from the other files 
from code_vault import CodeVault
from logic_puzzle import LogicPuzzle
from cipher_puzzle import CipherPuzzle

#makes the objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

#stores the puzzles in a cool list
escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    while not puzzle.get_status() and not puzzle.is_locked_out():
        user_answer = input("What's your answer scallywag?: ")
        if puzzle.check_answer(user_answer):
            print("YARG! You're correct lad. Ye solved the puzzle!")
        else:
            print("Incorrect. Try again, ye scallywag!")
            if puzzle.is_locked_out():
                print("That's enough attempts for ya. Ye be locked out of this puzzle till pigs fly!")

def get_current_puzzle():
  for puzzle in escape_puzzles:
    if not puzzle.get_status():
      return puzzle
  return None


def view_progress():
   for i in range(3):
    puzzle = escape_puzzles[i]
    
    if puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - AVAILABLE")
        print("2. Logic Console - LOCKED")
        print("3. Final Security Lock - LOCKED")

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SOLVED")
        print("2. Logic Console - AVAILABLE")
        print("3. Final Security Lock - LOCKED")

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SOLVED")
        print("2. Logic Console - SOLVED")
        print("3. Final Security Lock - AVAILABLE") 

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SOLVED")
        print("2. Logic Console - SOLVED")
        print("3. Final Security Lock - SOLVED") 

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - AVAILABLE")
        print("3. Final Security Lock - LOCKED")   

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SOLVED")
        print("3. Final Security Lock - AVAILABLE") 

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SOLVED")
        print("3. Final Security Lock - SOLVED") 


    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SECURITY LOCKED")
        print("3. Final Security Lock - AVAILABLE") 

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SECURITY LOCKED")
        print("3. Final Security Lock - SECURITY LOCKED") 

    elif puzzle.get_status():
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SECURITY LOCKED")
        print("3. Final Security Lock - SOLVED") 


    else:
        print(" ===== PUZZLE PROGRESS =====")
        print("1. Cipher Terminal - SECURITY LOCKED")
        print("2. Logic Console - SECURITY LOCKED")
        print("3. Final Security Lock - SOLVED") 

def view_attempts(puzzles):
  print("===== INCORRECT ATTEMPTS =====")
  total_attempts = 0

  for puzzle in escape_puzzles:
    print(f"{puzzle.name}: {puzzle.incorrect_attempts}")
    total_attempts += puzzle.incorrect_attempts

    print(f"Total Incorrect Attempts: {total_attempts}")