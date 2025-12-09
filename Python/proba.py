import tkinter as tk
from tkinter import messagebox

def fetch_orders():
    """Szimulált lekérdezés: csak kiír egy teszt üzenetet."""
    date = entry_date.get()  # Felhasználó által megadott dátum
    if not date:
        messagebox.showerror("Hiba", "Kérjük, adjon meg egy dátumot!")
        return

    # Eredmény szimulálása
    output_text.delete(1.0, tk.END)  # Korábbi eredmények törlése
    output_text.insert(tk.END, f"A(z) {date} dátumhoz tartozó megrendelések: (szimulált adat)\n")
    output_text.insert(tk.END, "1. Megrendelés ID: 101, Név: Kovács János\n")
    output_text.insert(tk.END, "2. Megrendelés ID: 102, Név: Szabó Anna\n")

# Tkinter ablak létrehozása
root = tk.Tk()
root.title("Megrendelések Lekérdezése")

# Címke a dátumhoz
label_date = tk.Label(root, text="Adjon meg egy dátumot (YYYY-MM-DD):")
label_date.pack()

# Dátum beviteli mező
entry_date = tk.Entry(root)
entry_date.pack()

# Gomb a lekérdezés indításához
button_fetch = tk.Button(root, text="Lekérdezés", command=fetch_orders)
button_fetch.pack()

# Eredmény megjelenítési mező
output_text = tk.Text(root, height=15, width=50)
output_text.pack()

# Tkinter ablak futtatása
root.mainloop()
