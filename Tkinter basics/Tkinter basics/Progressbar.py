from tkinter import *
from tkinter.ttk import *
import time

window = Tk()
window.geometry("500x300")
progress=Progressbar(window,orient=HORIZONTAL,length=100,mode="determinate")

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

progress.pack()

b1 = Button(window,text="Start",command=bar)
b1.pack()

progress2 = Progressbar(window,mode="indeterminate")
progress2.pack()
progress2.start()

window.mainloop()