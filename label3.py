from tkinter import *

root = Tk()

photo = PhotoImage(file="ginger.png")
label = Label(root, image=photo)
label.pack()

root.mainloop()
