import tkinter as tk
from tkinter import messagebox

class Example:

    def __init__(self, root):
        self.root = root
        self.root.title("Welcome App")
        self.root.geometry("600x400")

        # label
        label = tk.Label(root, text="Enter your name:")
        label.place(x=50, y=50)

        # text box
        self.name_box = tk.Entry(root, width=25)
        self.name_box.place(x=50, y=80)

        # button
        greet_btn = tk.Button(root, text="Greet Me", command=self.greet_user)
        greet_btn.place(x=50, y=120)

    def greet_user(self):
        name = self.name_box.get()

        if name.strip() == "":
            messagebox.showerror("Error", "Please type your name first!")
        else:
            messagebox.showinfo("Greeting", f"Welcome {name}!")

root = tk.Tk()
app = Example(root)
root.mainloop()