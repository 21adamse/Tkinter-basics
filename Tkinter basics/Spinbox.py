from tkinter import *

def showdata():
    data = spin.get()
    print(data)
window = Tk()
window.geometry("700x500")

spin = Spinbox(window,from_=0,to=10,width=50,font=(None,20),increment=0.5,format='%05.2f',state='readonly')
spin.pack()

b1 = Button(window,text="Submit",command=showdata)
b1.pack()

window.mainloop()