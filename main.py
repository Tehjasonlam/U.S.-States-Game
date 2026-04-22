import turtle
import pandas

screen = turtle.Screen() #creates the screen
screen.title("U.S. States Game") #creates the title
image = "blank_states_img.gif" #takes the image in to a class
screen.addshape(image) #makes the screen take shape of the image
turtle.shape(image) #make the turtle the image

data = pandas.read_csv("50_states.csv") # importing the csv
all_states = data.state.tolist() # add the states to a new list
guessed_states = [] #the user guess of states

while len(guessed_states) < 50: #keeps going until the user get all 50 states
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct",
                                    prompt="What's another state's name? ").title()

    if answer_state == "Exit":
        missed_states = [state for state in all_states if state not in guessed_states]
        df = pandas.DataFrame(missed_states)
        df.to_csv("Missed States.csv")
        break

    if answer_state in all_states:
        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state)




screen.exitonclick()
