from tkinter import *
from tkinter import ttk

def oncomboclick(event):
    selectedvalue = combo.get()
    print(selectedvalue)
def onbuttonclick():
    selectedvalue = combo.get()
    print(selectedvalue)

window=Tk()
window.geometry("500x500")

label = ttk.Label(window,text="Select favourite sports",font="helvetica",relief=SUNKEN)
label.pack()

button = ttk.Button(window,text="Submit",cursor="hand2",command=onbuttonclick)
button.pack()

combo = ttk.Combobox(window,values=["tennis","football","hockey","climbing","netball"],state="readonly",width=30)
combo.pack()

#combo.bind("<<ComboboxSelected>>",oncomboclick)

window.mainloop()