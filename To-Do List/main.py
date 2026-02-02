from tkinter import *
from tkinter import messagebox

#Function add is handling logic of adding new task with checking that is already available or not.
def add(add_input):
    data = add_input.get()
    task_list = list(to_do_list_listbox.get(0,END))
    if data == "":
        messagebox.showerror("Warning","Please Enter Task.")
    elif data.title() in task_list:
        messagebox.showerror("Warning", "The task is already added.")
    else:
        to_do_list_listbox.insert(END, data.title())
        messagebox.showinfo("Success", "Task is successfully added to List.")

#This function is used to create a new window of add task
def create_fun():
    create_window = Toplevel(window)
    create_window.title("Create")
    create_window.config(padx=100, pady=50)
    create_window.lift()
    create_window.attributes('-topmost',True)

    add_label = Label(create_window,text="Add : ")
    add_label.grid(row=0,column=0)
    add_input = Entry(create_window,width=50)
    add_input.grid(row=0,column=1)
    button = Button(create_window,text="Add",command=lambda:add(add_input))
    button.grid(row=3,column=1,pady=30)
    create_window.mainloop()

#Completed function handle logic about task completion and its validation like once completed can't click again.
def completed():
    selected_task = to_do_list_listbox.curselection()
    try:
        selected_text = to_do_list_listbox.get(to_do_list_listbox.curselection()[0])
        if "Completed" in selected_text:
            messagebox.showinfo("Completed","The task is already completed.")
        else:
            to_do_list_listbox.delete(selected_task)
            completed_task = f"{selected_text} ---- Completed."
            to_do_list_listbox.insert(END,completed_task)
            messagebox.showinfo("Success","Congrats for completing task.")
    except IndexError:
        messagebox.showerror("Error","Select Task From Above List,")

#Main window
window = Tk()
window.title("To-Do List")
window.config(padx=100,pady=50)

#Frame for listbox
frame = Frame(width=1000,height=800,background="lightgrey")

label = Label(frame,text="Your Task",font=("Arial",22,"bold"),background="lightgrey")
label.place(x=450,y=20)

to_do_list_listbox =Listbox(frame,width=112,height=38,font=("Arial",11))
to_do_list_listbox.place(x=50,y=80)

frame.grid(column=0,columnspan=2,row=0)

create = Button(text="Add",width=20,height=2,command=create_fun,background="lightblue")
create.grid(column=0,row=1,pady=10)


done = Button(text="Completed",width=20,height=2,command=completed,background="lightgreen")
done.grid(column=1,row=1,pady=10)

window.mainloop()