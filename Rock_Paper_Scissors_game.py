# The Rock, Paper, Scissors game:
import random
# 1- We define the ASCII ART in variables for easy change any time!
rock_ascii = '''
   _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
        
'''
paper_ascii = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

'''
scissors_ascii = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
print("\nWelcome to the Rock, Paper, Scissors game:")
confirm = input("Press Enter to continue or type(Help) for the rules:\n").lower()
if confirm == "Help":
    print('''
          ******Rules******
          1) You choose and the computer chooses
          2) Rock smashes Scissors -> Rock wins             
          3) Scissors cut the Paper -> Scissors wins
          4) Paper covers Rock -> Paper wins
''')
else:
    print("\nGame is starting...")
user_choice = (input("Enter your choice: (Rock, Paper, Scissors) \n")).lower()     
if user_choice not in ["rock", "paper", "scissors"]:
    print("Invalide choice, Please run the program again and choose Rock, Paper or Scissors")
# 2-desplay user choice in ASCII:
if user_choice ==  "rock":
    print(f"\nYou choose:\n{rock_ascii}") 
elif user_choice ==  "paper":
    print(f"\nYou choose:\n{paper_ascii}")
else:
    print(f"\nYou choose:\n{scissors_ascii}")
# 3- Computer choice :
computer_choice = random.randchoice(["rock", "paper", "scissors"])

if computer_choice == "rock":
    print(f"\nComputer chose:\n{rock_ascii}")
elif computer_choice == "paper":
    print(f"\nComputer chose:\n{paper_ascii}")
else:  
    print(f"\nComputer chose:\n{scissors_ascii}")
# 4- Determine the winner:
if  user_choice ==  computer_choice:
    print("It is a tie!")  
elif (
    (user_choice ==  "rock" and computer_choice == "scissors" )
    or
    (user_choice ==  "paper" and computer_choice == "rock" )
    or
    (user_choice ==  "scissors" and computer_choice == "paper")
):
    print(f"You win!{user_choice} beats {computer_choice}.")  
else:
     print(f"You lose!{computer_choice} beats {user_choice}.")