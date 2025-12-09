import tkinter as tk  # Import the tkinter module
root = tk.Tk()     # Create the root window
root.title('Basic Tkinter Window')  # Set the window title
root.geometry('400x100')    # Set the window size
label = tk.Label(root, text='Hello World')  # Create a label
label.pack()    # Add the label to the window
root.mainloop()     # Start the main event loop
