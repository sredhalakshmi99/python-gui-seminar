from tkinter import *


root = Tk()
root.title("Styled Label Example")
root.geometry("400x200")

label = Label(
		root,
		text="Welcome to my App!",
		bg="black",
		fg="white",
		font=("Helvetica", 18, "bold"),
		padx=100,
		pady=10,
		relief="ridge",
		borderwidth=5,
		anchor="s"
	)
label.pack(pady=10)
root.mainloop()
