import tkinter as tk
from tkinter import messagebox



root = tk.Tk()
root.title("AS400 Manager")

query_button = tk.Button(root, text="Lekérdezés")
query_button.pack(pady=10)  # padding-y 10px    # pack() - elhelyezés   

result_text = tk.Text(root, width=50, height=15)    # szövegmező        # width - szélesség, height - magasság
result_text.pack(pady=10)   # padding-y 10px

root.mainloop()