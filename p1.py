import random

item_list = ["Rock","Paper","Scissor"]
user_choice=input("Enter your move: Rock, Paper, Scissor = ")
comp_choice= random.choice(item_list)

print(f"User Choice= {user_choice}, Computer Choice= {comp_choice}")

if user_choice==comp_choice:
     print("Both Choices Same: = Match Tie!")

elif user_choice== "Rock":
     if comp_choice== "Paper":
          print("Paper Covers the Rock = Computer Win")
     else:
      print("Rock Smashes Scissor = You Win")


elif user_choice== "Paper":
    if comp_choice== "Scissor":
        print("Scissor Cut The Paper = Computer Win")
    else:
        print("Paper Cover The Rock = You Win")

elif user_choice == "Scissor":
    if comp_choice== "Rock":
        print("Rock Smashes Scissor = Computer Win")
    else:
        print("Scissor Cut the Paper = You Win")