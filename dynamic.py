from tkinter import *
import time


root = Tk()
root.geometry("400x200")
label = Label(root, text="Loading...", font=("Arial", 14))
label.pack(pady=20)

root.update()
time.sleep(2)
label.config(text="Loaded successfully!")

root.mainloop()
