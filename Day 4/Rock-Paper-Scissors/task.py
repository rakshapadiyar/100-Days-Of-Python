rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random
list = ["rock","paper","scissors"]
art = [rock,paper,scissors]
user_choice = int(input("Enter your choice : 1-Rock, 2-Paper, 3-Scissors : "))
computer_choice = random.randint(1,3)
if user_choice not in [1,2,3]:
    print("Invalid Choice. You Lose!")
else:
    print(f"You chose {list[user_choice-1]} \n {art[user_choice-1]} \n Computer chose {list[computer_choice-1]} \n {art[computer_choice-1]}")
    if user_choice == computer_choice:
        print("It's a tie")
    else:
         if user_choice == 1:
             if computer_choice == 2:
                 print("Computer Wins")
             else:
                 print("You Win!")
         elif user_choice == 2:
             if computer_choice ==1:
                 print("You Win!")
             else:
                 print("Computer Wins!")
         elif user_choice == 3:
             if computer_choice == 1:
                 print("Computer Wins!")
             else:
                 print("You Win!")