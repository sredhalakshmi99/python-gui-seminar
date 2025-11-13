from tkinter import *
import time

root = Tk()
root.title("Dynamic Image change example")

img1 = PhotoImage(file='ginger.png')
img2 = PhotoImage(file='annie.png')

label = Label(root, image=img1)
label.pack(pady=20)

root.update()
time.sleep(2)

label.config(image=img2)

root.mainloop()
