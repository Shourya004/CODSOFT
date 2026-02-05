from tkinter import *



def add():
    f1 = float(first_number_input.get())
    f2 = float(second_number_input.get())
    ans = f1+f2
    answer_value.config(text=f"{ans}")

def subtract():
    f1 = float(first_number_input.get())
    f2 = float(second_number_input.get())
    ans = f1-f2
    answer_value.config(text=f"{ans}")

def multiply():
    f1 = float(first_number_input.get())
    f2 = float(second_number_input.get())
    ans = f1*f2
    answer_value.config(text=f"{ans}")

def divide():
    f1 = float(first_number_input.get())
    f2 = float(second_number_input.get())
    ans = f1/f2
    answer_value.config(text=f"{ans}")

window = Tk()
window.geometry("500x600")
window.config(padx=10,pady=20)
window.title("Calculator")

label = Label(text="Calculator",font=("Arial",22,"bold"))
label.place(x=150,y=0)

first_number_label = Label(text="Enter first number",font=("Arial",15))
first_number_label.place(x=20,y=50)
first_number_input = Entry(background="lightgrey")
first_number_input.place(x=220,y=60)

second_number_label = Label(text="Enter second number",font=("Arial",15))
second_number_label.place(x=20,y=90)
second_number_input = Entry(background="lightgrey")
second_number_input.place(x=230,y=100)

operation_label = Label(text="Select Operation",font=("Arial",19,"bold"))
operation_label.place(x=130,y=150)

add_button = Button(text="Add (+)",command=add,font=("Arial",13),width=10,height=1,background="black",foreground="white")
add_button.place(x=60,y=220)
subtract_button = Button(text="Subtract (-)",command=subtract,font=("Arial",13),width=10,height=1,background="black",foreground="white")
subtract_button.place(x=300,y=220)
multiply_button = Button(text="Multiply (x)",command=multiply,font=("Arial",13),width=10,height=1,background="black",foreground="white")
multiply_button.place(x=60,y=290)
divide_button = Button(text="Divide (/)",command=divide,font=("Arial",13),width=10,height=1,background="black",foreground="white")
divide_button.place(x=300,y=290)

answer_label = Label(text="Answer",font=("Arial",15))
answer_label.place(x=200,y=400)
answer_value = Label(text="",background="lightgreen",font=("Arial",12),width=40)
answer_value.place(x=55,y=450)

window.mainloop()