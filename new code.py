# import modules for the game
import random
import curses

# initialize the curser library
screen = curses.initscr()

# hide the mouse curser
curses.curs_set(0)

# get max screen height and width
screen_height, screen_width = screen.getmaxyx()

# creat a new window
window = curses.newwin(screen_height, screen_width, 0, 0)

# allow window to receive input from keyboard
window.keypad(True)

# set the delay for updating the screen
window.timeout(125)

# set x,y coordination of the initial position of snake head
snk_x = screen_width // 4
snk_y = screen_height // 2

# define the initial position of snake body
snake = [
    [snk_y, snk_x],
    [snk_y, snk_x - 1],
    [snk_y, snk_x - 2]
]

# create food in the middle of the window (FIX: curses uses y, x coordinates!)
food = [screen_height // 2, screen_width // 2]

# add the food using "DIAMOND" shape from curses module
window.addch(food[0], food[1], curses.ACS_DIAMOND)

# set initial movement direction to the right
key = curses.KEY_RIGHT

# create game loop that loops forever till the user loses or quits
while True:
    # get the next key that will be pressed by user
    next_key = window.getch()

    # if user doesn't input anything, key remains same
    key = key if next_key == -1 else next_key

    # if it collides close the window & exit program
    if snake[0][0] in [0, screen_height] or snake[0][1] in [0, screen_width] or snake[0] in snake[1:]:
        curses.endwin()
        quit()

    # create a copy of the current head coordinates
    new_head = [snake[0][0], snake[0][1]]

    # adjust the new head coordinates based on the key pressed
    if key == curses.KEY_DOWN:
        new_head[0] += 1
    if key == curses.KEY_UP:
        new_head[0] -= 1
    if key == curses.KEY_RIGHT:
        new_head[1] += 1
    if key == curses.KEY_LEFT:
        new_head[1] -= 1

    # insert new head to the first position of snake list
    snake.insert(0, new_head)

    # FIX: Corrected indentation for the food-eating logic
    if snake[0] == food:
        food = None
        # while food is removed generate new food
        while food is None:
            new_food = [
                random.randint(1, screen_height - 2),
                random.randint(1, screen_width - 2)
            ]
            food = new_food if new_food not in snake else None

        window.addch(food[0], food[1], curses.ACS_DIAMOND)
    else:
        # if food isn't eaten, pop the tail off to maintain snake length
        tail = snake.pop()
        window.addch(tail[0], tail[1], ' ')

    # draw the new head of the snake
    window.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)