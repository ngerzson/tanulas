 #Egyszerű belépési rendszer Pythonban
users = {"admin": "password123", "user1": "pass1234"}  # Felhasználók és jelszavak

def login_system():
    print("Üdvözlünk a belépési rendszerben!")
    username = input("Add meg a felhasználóneved: ")
    password = input("Add meg a jelszavad: ")

    if username in users and users[username] == password:
        print(f"Sikeres belépés! Üdvözlünk, {username}.")
    else:
        print("Hibás felhasználónév vagy jelszó.")

# A belépési rendszer futtatása
login_system()