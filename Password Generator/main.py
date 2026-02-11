import random
from tkinter import *
import pyperclip

#generates password according to user chosen length
def password_generator():
    characters = ['a','!', '#', '$', '%', '&', '(', ')', '*', '+','0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    total_length  = int(length.get())
    password_list = [random.choice(characters) for char in range(total_length)]
    random.shuffle(password_list)

    generated_password = "".join(password_list)
    pyperclip.copy(generated_password)

    password.delete(0,END)
    password.insert(0, generated_password)

#UI setup
window = Tk()
window.title("My Password Manager")
window.config(padx=50, pady=50)
window.geometry("600x600")

label1 = Label(text="Password Length:")
label1.place(x=40,y=210)

length = Entry(width=35)
length.insert(0,"10")
length.place(x=150,y=210)
length.focus()

label3 = Label(text="Password:")
label3.place(x=40,y=250)

password = Entry(width=35)
password.place(x=110,y=250)

pass_button = Button(text= "Generate Password" ,background="lightgreen", command=password_generator)
pass_button.place(x=180,y=295)

canvas = Canvas(width=200, height=200)
photo = PhotoImage(file= "logo.png")
canvas.create_image(100,100, image= photo)
canvas.grid(row= 0,column=1)


window.mainloop()