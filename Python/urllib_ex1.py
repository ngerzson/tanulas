import requests
from bs4 import BeautifulSoup

def spidering_example(url):
    try:
        # Kérdés a weboldalhoz
        response = requests.get(url)    # GET kérés küldése a weboldalhoz
        response.raise_for_status()  # Ellenőrzés a hibákra

        # HTML feldolgozása
        soup = BeautifulSoup(response.text, 'html.parser')  # HTML feldolgozása

        # Az összes hivatkozás (link) keresése
        links = []  # Lista a linkek tárolására
        for link in soup.find_all('a', href=True):
            links.append(link['href'])

        # Eredmények kiírása
        print(f"Talált linkek a(z) {url} oldalon:") # Az oldal címe
        for l in links: # Az összes link kiírása
            print(l)

    except requests.exceptions.RequestException as e:
        print(f"Hiba történt: {e}")

# Használat
spidering_example('https://dax.do')    # Példa weboldal
