import turtle
import pandas
from pandas.core.interchange.dataframe_protocol import DataFrame

screen = turtle.Screen()
screen.title("US States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
all_states = pandas.read_csv("50_states.csv")
state_names = all_states["state"]
score = 0
listed_states = []
writing = turtle.Turtle()
writing.penup()
writing.hideturtle()


while score != 50:
    answer_state = screen.textinput(title=f"{score}/50 Guess the State", prompt="What States do you know?").title()
    loco = -1
    if answer_state == "Exit":
        break
    for state in all_states["state"]:
        loco += 1
        #print(state)
        if answer_state == state and state not in listed_states:
            score += 1
            listed_states.append(state)
            x = all_states.loc[loco].at["x"]
            y = all_states.loc[loco].at["y"]
            print(f"X is at: {x} Y is at {y}")
            writing.goto(x, y)
            writing.write(arg=f"{answer_state}")
            # print(listed_states)

#states_to_learn
with open("States_to_learn.csv", mode="w") as file:
    missing_states = [missing for missing in state_names if missing not in listed_states]
    new_data = pandas.DataFrame(missing_states)
    new_data.to_csv("States needed learning.csv")
    # for missing in state_names:
    #     if missing not in listed_states:
    #         missing_states.append(missing)
    #         file.write(f"{missing_states}\n")




