from tkinter import *
from tkinter import messagebox
import random
window=Tk()
window.title("Rock, Paper, scissors game")
window.geometry("400x400")
choices=["Rock","Paper","Scissors"]
def rock():
    choice=choices[0]
    game(choice)
def paper():
    choice=choices[1]
    game(choice)
def scissors():
    choice=choices[2]
    game(choice)
lbl=Label(window,text="Welcome to rock, paper, scissors. Pick your choice",anchor=CENTER)
btn1=Button(window,text=choices[0],width=50,height=50,command=rock)
btn2=Button(window,text=choices[1],width=50,height=50,command=paper)
btn3=Button(window,text=choices[2],width=50,height=50,command=scissors)
def game(choice):
    random_choice=random.choice(choices)
    label=Label(text=f"Computer choice is: {random_choice}")
    label.place(relx=0.5,y=300)
    if random_choice==choice:
        messagebox.showinfo("Game message","It is a tie!")
    elif (random_choice==choices[0] and choice==choices[1]) or (random_choice==choices[1] and choice==choices[2]) or (random_choice==choices[2] and choice==choices[0]):
        messagebox.showinfo("Game message","You lose.")
    elif (random_choice==choices[0] and choice==choices[2]) or (random_choice==choices[1] and choice==choices[0]) or (random_choice==choices[2] and choice==choices[1]):
        messagebox.showinfo("Game message","You Win!")
lbl.place(x=80,y=50)
btn1.place(x=100,y=150,width=50,height=50)
btn2.place(relx=0.5,y=150,width=50,height=50)
btn3.place(x=300,y=150,width=50,height=50)
window.mainloop()