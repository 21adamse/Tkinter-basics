from tkinter import *
from tkinter import ttk
from tkinter import messagebox

def showchoice():
    choice = colour.get()
    messagebox.showinfo("Your choice","You chose {}".format(choice))
    
window = Tk()
window.geometry("500x500")

label = Label(window,text="Choose colour")
label.pack()

#Radio buttons 

colour = StringVar(value="")

redbutton = ttk.Radiobutton(window,text="Red",value="Red",variable=colour)
redbutton.pack()

bluebutton = ttk.Radiobutton(window,text="Blue",value="Blue",variable=colour)
bluebutton.pack()

greenbutton = ttk.Radiobutton(window,text="Green",value="Green",variable=colour)
greenbutton.pack()

button = Button(window,text="Show choice",command=showchoice)
button.pack()

label = Label(window,text="Select favourite sports")
label.pack()

footballbool = BooleanVar(value=True)
basketballbool = BooleanVar(value=True)
hockeybool = BooleanVar()
tennisbool = BooleanVar()
runningbool = BooleanVar()
checkbutton1 = Checkbutton(window,text="Football",variable=footballbool)
checkbutton1.pack()
checkbutton2 = Checkbutton(window,text="Basketball",variable=basketballbool)
checkbutton2.pack()
checkbutton3 = Checkbutton(window,text="Hockey",variable=hockeybool)
checkbutton3.pack()
checkbutton4 = Checkbutton(window,text="Tennis",variable=tennisbool)
checkbutton4.pack()
checkbutton5 = Checkbutton(window,text="Running",variable=runningbool)
checkbutton5.pack()

button = Button(window,text="Show choice",command=showchoice)
button.pack()

window.mainloop()