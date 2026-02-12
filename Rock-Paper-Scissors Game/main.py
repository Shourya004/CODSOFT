import random
from tkinter import *
from tkinter import messagebox

ai_score = 0
your_score = 0
choice_for_game = ["Rock","Paper","Scissor"]
choice_for_game_img = ["rock.png","paper.png","scissors.png"]

def ai_choice():
    choice= random.randint(0,2)
    global ai_photo
    ai_photo = PhotoImage(file=choice_for_game_img[choice])
    ai_img.config(image=ai_photo,width=200,height=200)
    ai_choice_label.config(text=f"Computer chosed {choice_for_game[choice]}.")
    return choice

def rock():
    global photo
    photo = PhotoImage(file="rock.png")
    user_img.config(image=photo,width=200,height=200)
    user_choice_label.config(text="You chosed Rock.")
    ai = ai_choice()
    result(user_input=0,random_no=ai)

def paper():
    global photo
    photo = PhotoImage(file="paper.png")
    user_img.config(image=photo,width=200,height=200)
    user_choice_label.config(text="You chosed Paper.")
    ai = ai_choice()
    result(1,random_no=ai)

def scissor():
    global photo
    photo = PhotoImage(file="scissors.png")
    user_img.config(image=photo, width=200, height=200)
    user_choice_label.config(text="You chosed Scissor.")
    ai = ai_choice()
    result(2,random_no=ai)

def result(user_input,random_no):
    global ai_score
    global your_score
    if (user_input == 0 and random_no == 1) or (user_input == 1 and random_no == 2) or (user_input == 2 and random_no == 0):
        ai_score += 1
        score_label.config(text=f"AI = {ai_score} | You = {your_score}")

    if (user_input == 0 and random_no == 2) or (user_input == 1 and random_no == 0) or (user_input == 2 and random_no == 1):
        your_score += 1
        score_label.config(text=f"AI = {ai_score} | You = {your_score}")

    if user_input == random_no:
        score_label.config(text=f"AI = {ai_score} | You = {your_score}")



# UI Set-Up
window = Tk()
window.title("Rock-Paper-Scissors Game")
window.geometry("600x600")

want_to_play = messagebox.askyesno("Confirm","There are some rules for the games:-\n"
                              "1) Rock wins on scissor.\n"
                              "2)Paper wins on rock.\n"
                              "3)Scissors wins on paper.")
if want_to_play:
    score_label = Label(text=f"AI = {ai_score} | You = {your_score}",font=("Arial",15,"bold"))
    score_label.place(x=230,y=10)

    choice_label = Label(text="----------Choose any one from below----------",font=("Arial",12))
    choice_label.place(x=150,y=50)

    rock_button = Button(text="Rock 🪨",font=("Arial",12),width=15,background="lightgrey",command=rock)
    rock_button.place(x=40,y=100)

    paper_button = Button(text="Paper 📃",font=("Arial",12),width=15,background="lightblue",command=paper)
    paper_button.place(x=230,y=100)

    scissor_button = Button(text="Scissor ✂️",font=("Arial",12),width=15,background="lightpink",command=scissor)
    scissor_button.place(x=420,y=100)

    photo = PhotoImage(file= "paper.png")
    user_img = Label(image=photo,width=200,height=200)
    user_img.place(x=200,y=150)
    user_choice_label = Label(text="Your Choice")
    user_choice_label.place(x=40,y=200)

    ai_photo = PhotoImage(file= choice_for_game_img[0])
    ai_img = Label(image=ai_photo,width=200,height=200)
    ai_img.place(x=200,y=350)
    ai_choice_label = Label(text="AI Choice")
    ai_choice_label.place(x=40,y=400)

    window.mainloop()