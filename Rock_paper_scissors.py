import random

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
computer = random.randint(0,2)

you_choose = (int(input("What do you choose? "
                        "Type 0 for Rock, 1 for Paper "
                        "and 2 for Scissors.\n")))

chosen = [rock, paper, scissors]

if 3 <= you_choose or you_choose < 0:
    print("You typed an invali number. You lose.")

else:
    print("You chose\n" + chosen[you_choose])
    print("Computer chose:\n" + chosen[computer])

    if you_choose == 0:
        if computer == 0:
            print("It's a tie")
        elif computer == 1:
            print("You lose")
        else:
            print("You won")

    elif you_choose == 1:
        if computer == 0:
            print("You won")
        elif computer == 1:
            print("It's a tie")
        else:
            print("You lose")

    elif you_choose == 2:
        if computer == 0:
            print("You lose")
        elif computer == 1:
            print("You won")
        else:
            print("It's a tie")