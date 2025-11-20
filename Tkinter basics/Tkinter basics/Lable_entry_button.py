import tkinter as tk

window = tk.Tk()
window.geometry("900x700")
window.title("Basic widgets")
window.config(bg="blue")

name_label = tk.Label(window,text="Ewan",fg="green",bg="yellow",font=("helvetica",40),width=10,height=2,anchor=tk.W,bd=5,relief=tk.SUNKEN)
name_label.pack(pady=30,side="left")

name_entry = tk.Entry(window,width=20,font=("calibri",30),fg="red",bg="black",bd=8,relief=tk.GROOVE)
name_entry.pack(side="right")

name_button = tk.Button(window,width=10,text="PRESS ME",font=("comic sans",20),bg="purple",fg="orange",command=window.destroy)
name_button.pack()



window.mainloop()