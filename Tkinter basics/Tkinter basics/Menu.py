from tkinter import *
from tkinter.ttk import *

window = Tk()
window.geometry("500x300")
menubar = Menu(window)

file = Menu(menubar,tearoff=1)
menubar.add_cascade(label="File",menu=file)
file.add_command(label="Open")
file.add_command(label="Save")
file.add_command(label="New")
file.add_separator()
file.add_command(label="Exit")

edit = Menu(menubar,tearoff=1)
menubar.add_cascade(label="Edit",menu=edit)
edit.add_command(label="Cut")
edit.add_command(label="Copy")
edit.add_command(label="Paste")

view = Menu(menubar,tearoff=1)
menubar.add_cascade(label="View",menu=view)
view.add_command(label="Search")
view.add_command(label="Run")
view.add_command(label="Testing")

window.config(menu=menubar)
window.mainloop()