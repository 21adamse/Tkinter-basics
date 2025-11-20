from tkinter import *

foods=["Chocolate","Sweets","Sandwiches","Cake","Crisps","Fruit","Vegtables","Yogurt"]
window=Tk()
window.geometry("400x400")

scroll=Scrollbar(window)
scroll.pack(side=RIGHT,fill=Y)
listbox=Listbox(window,width=10,height=3,yscrollcommand=scroll.set)
i=1
for food in foods:
    listbox.insert(i,food)
    i+=1
listbox.pack()

scroll.config(command=listbox.yview)
window.mainloop()