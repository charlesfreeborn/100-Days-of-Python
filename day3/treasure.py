# the day3 project - hard coded by me.
# The challenge was to build a treasure quest game using the conditinals and nested if..else statements.


print("Welcome to the treasure hunt game!")
print(''',---------------------------------------.---------.
|                                       |         |
|    ,-----------------------------.    |    .    |
|    |                             |    |    |    |
|    |    ,-------------------.    |    |    |    |
|    |    |                   |    |    |    |    |
|    |    `----     ,----     |    |    |    |    |
|    |              | X       |    |    |    |    |
|    |    ,---------"---------:    |    `----'    |
|    |    |                   |    |              |
|    `----:    ,---------.    |    `---------.    |
|         |    |         |    |              |    |
|    .    |    |    .    |    |     ---------'    |
|    |    |    |    |    |    |                   |
:----'    |    |    |    |    |    ,--------------:
|         |    |    |    |    |    |              |
|    .    |    `----'    |    |    |     ----.    |
|    |    |              |    |    |         |    |
|    `----"---------     |    |    `---------'    |
|                        |    |                   |
`------------------------'    `-------------------'
      ''')

# todo: start by asking the user the direction they want to go
direction = input("Which direction do you want to go - 'left' or 'right'? ").lower()

# condtionals - if right, game over, if left, ask to swim or wait.

if direction == "right":
    print("Fall into a hole: Game Over!")
elif direction == "left":
    means_of_movement = input("Do you want to swim or wait? ")
    if means_of_movement == "swim":
        print("Attacked by a trout. Game Over")
    elif means_of_movement == "wait":
        enter_door = input("Which color of door do you want to enter - red, blue, or yellow? ")
        if enter_door == "red":
            print("Burned by fire. Game Over")
        elif enter_door == "blue":
            print("Eaten by beasts. Game over")
        else:
            print("You Won!!!")
else:
    print("Game Over!")