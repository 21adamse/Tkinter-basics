from tkinter import *
from tkinter.ttk import *
import time

window = Tk()
window.geometry("800x600")
window.config(bg="red")

progress=Progressbar(window,orient=HORIZONTAL,length=150,mode="determinate")

def bar():
    progress["value"] = 20 
    window.update_idletasks()
    time.sleep(1)

    progress["value"] = 40
    window.update_idletasks()
    time.sleep(1)

    progress["value"] = 50
    window.update_idletasks()
    time.sleep(1)

    progress["value"] = 80
    window.update_idletasks()
    time.sleep(1)

    progress["value"] = 95
    window.update_idletasks()
    time.sleep(1)

    progress["value"] = 100
    window.update_idletasks()
    time.sleep(1)

email_label = Label(window,text="Email:")
email_label.place(x=280,y=50)

email_entry = Entry(window,width=30)
email_entry.place(x=330,y=50)

pass_label = Label(window,text="Password:")
pass_label.place(x=270,y=100)

pass_entry = Entry(window,width=30)
pass_entry.place(x=340,y=100)

name_label1 = Label(window,text="Desert: Ice cream, Ice lolly, Chocolate cake, None?")
name_label1.place(x=260,y=350)

name_entry1 = Entry(window,width=30)
name_entry1.place(x=200,y=380)

n = IntVar()
spin1 = Spinbox(window,from_=0,to=10)
spin1.place(x=420, y=380)

name_label2 = Label(window,text="Beverage: Fanta, Cola, Orange juice, Water, None?")
name_label2.place(x=260,y=270)

name_entry2 = Entry(window,width=30)
name_entry2.place(x=200,y=300)

n = IntVar()
spin2 = Spinbox(window,from_=0,to=10)
spin2.place(x=420, y=220)

name_label3 = Label(window,text="Sandwich: BLT, Chicken, Veg, None?")
name_label3.place(x=280,y=190)

name_entry3 = Entry(window,width=30)
name_entry3.place(x=200,y=220)

n = IntVar()
spin3 = Spinbox(window,from_=0,to=10)
spin3.place(x=420, y=300)


progress.pack(side="bottom")
b1 = Button(window,text="Submit order",command=bar)
b1.place(x=360,y=500)

window.mainloop()