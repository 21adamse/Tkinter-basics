from tkinter import *
from tkinter import messagebox

def showmessage():
    messagebox.showinfo("Information","This is a message")

def showwarning():
    messagebox.showwarning("Warning","This is a warning")

def showerror():
    messagebox.showerror("Error","This is an error")

def showquestion():
    answer=messagebox.askquestion("Question","Is this a question?")
    print(answer)

def showcancel():
    answer=messagebox.askyesnocancel("Cancel","Do you want to save your file?")
    if answer is True:
        messagebox.showinfo("Info","You have saved your file")
    elif answer is False:
        messagebox.showwarning("Warning","You did not save changes")
    else:
        messagebox.showerror("Error","You did not give an answer")

window = Tk()
window.geometry("500x500")

infobutton = Button(window,text="Show message",command=showmessage)
infobutton.pack()

warningbutton = Button(window,text="Show warning",command=showwarning)
warningbutton.pack()

errorbutton = Button(window,text="Show error",command=showerror)
errorbutton.pack()

questionbutton = Button(window,text="Show question",command=showquestion)
questionbutton.pack()

yesnocancelbutton = Button(window,text="Show file options",command=showcancel)
yesnocancelbutton.pack()

window.mainloop()