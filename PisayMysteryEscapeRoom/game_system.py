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
    return puzzle.get_status()

def get_current_puzzle():
  for puzzle in escape_puzzles:
    if not puzzle.get_status():
      return puzzle
  return None


def view_progress():
    statuses = []
    found_active_or_blocked = False

    for i in range(3):
        puzzle = escape_puzzles[i]
        raw_status = puzzle.get_status()

        is_solved = raw_status in ("SOLVED", "solved", "completed", True)
        attempts = puzzle.get_attempts()

        if is_solved:
            status = "SOLVED"
        elif not found_active_or_blocked:
            found_active_or_blocked = True
            if attempts >= 3:
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        statuses.append(status)

    print(" ===== PUZZLE PROGRESS =====")
    print(f"1. Cipher Terminal - {statuses[0]}")
    print(f"2. Logic Console - {statuses[1]}")
    print(f"3. Final Security Lock - {statuses[2]}")

def view_attempts(puzzles=None):
  print("===== INCORRECT ATTEMPTS =====")
  total_attempts = 0

  for puzzle in escape_puzzles if puzzles is None else puzzles:
    attempts = puzzle.get_attempts()
    print(f"{puzzle.name}: {attempts}")
    total_attempts += attempts

  print(f"Total Incorrect Attempts: {total_attempts}")

def solve_current_puzzle():
  current_puzzle = get_current_puzzle()

  if current_puzzle is None:
    print("CONGRATULATIONS! All security locks are bypassed. You have escaped!")
    return


  if current_puzzle.is_locked_out():
    print(f"SECURITY WARNING: {current_puzzle.name} is locked out due to too many wrong answers")
    return

  is_correct = run_puzzle(current_puzzle)                            
  if is_correct:
    next_puzzle = get_current_puzzle()
    if next_puzzle is not None:
      print(f"The next puzzle is now here bro: {next_puzzle.name}.")
    else:
      print(
          "CONGRATULATIONS DUDE! You escaped!"
      )
  else:
    print("Returning to the main menu")
