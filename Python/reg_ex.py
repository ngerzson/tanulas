import re
import urllib.request

# URL az aktuális adat fájlhoz (a saját fájlod URL-jét használd)
url = 'http://py4e-data.dr-chuck.net/regex_sum_2149093.txt'

print("Adatok letöltése:", url)

# Fájl letöltése
response = urllib.request.urlopen(url)
data = response.read().decode()

print(data)

# Minden szám megtalálása a szövegben
numbers = re.findall(r'\d+', data)
print(numbers)

# A számok összegzése for ciklussal
total_sum = 0
for number in numbers:
    total_sum += int(number)  # Minden számot egész számra konvertálunk és hozzáadjuk az összeghez

# Az eredmény kiírása
print("A számok összege:", total_sum)