import random 
from game_logic import determine_winner 
from player import get_user_input
from computer import get_computer_choice
play_again = 'yes'
player_score = 0
computer_score = 0
while (play_again =='yes'):

    EMOJI_MAP = {
        "rock" : "✊",
        "paper" : "👋",
        "scissors": "✌️"
    }

    def get_emoji(choice):
        return EMOJI_MAP.get(choice)

    def welcome_user():
        print('Welcome to Rock, Paper, Scissors!')

    welcome_user()

    valid_choices = ('rock','paper','scissors')
    valid_play_again = ('yes','no')


    user_choice = get_user_input(valid_choices)

    print(f"You chose: {get_emoji(user_choice)}")

    computer_choice = get_computer_choice(valid_choices)

    print(f"Computer chose: {get_emoji(computer_choice)}")

    determine_winner(user_choice,computer_choice)

    result = determine_winner(user_choice,computer_choice,)

    if(result == 'You win!'):
        player_score+=1
    elif(result == 'You lose!'):
        computer_score +=1

    print(result)


    play_again = input("Do you want to play again? (yes/no): ")

    if(play_again not in valid_play_again):
        play_again = input("invalid response please enter yes or no ")

    if(play_again == 'no'):
        print('Thank you for playing')
        print(f"Your score: {player_score}")
        print(f"Computer score: {computer_score}")
        exit

#Throughout this project, you've practiced many core programming skills:

#Skill	How You Used It
#Variables	Tracked moves, scores, and game state
#Functions	Organized reusable logic (get_user_input(), get_computer_choice(), determine_winner(), etc)
#Loops	Built the game replay mechanic
#Conditionals	Evaluated user input and round results
#Lists & Tuples	Valid moves and winning combinations
#Modules	Splitting code into main.py, game_logic.py, player.py, and computer.py
#User Experience	Improving clarity, feedback, and polish
#Each of these tools is now part of your developer toolkit. As you continue to build, they'll only get sharper.