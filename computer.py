import random
valid_choices = ('rock','paper','scissors')

def get_computer_choice (valid_choices):
    computer_choice = random.choice(valid_choices)
    return computer_choice