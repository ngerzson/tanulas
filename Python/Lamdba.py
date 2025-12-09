def negyzet(x):
    """Visszaadja a bemeneti szám négyzetét."""
    return x * x   # A fenti függvény egy szám négyzetét adja vissza.   # A bemeneti számot megszorozza önmagával, és az eredményt visszaadja.
def gyök(x):
    """Visszaadja a bemeneti szám gyökét."""
    return x ** 0.5   # A fenti függvény egy szám gyökét adja vissza.   # A bemeneti számot a 0.5 kitevőre emeli, és az eredményt visszaadja.
def abszolut(x):
    """Visszaadja a bemeneti szám abszolút értékét."""
    return abs(x)   # A fenti függvény egy szám abszolút értékét adja vissza.   # A bemeneti szám abszolút értékét adja vissza.
def muvelet(func,szam):
    """Visszaadja a bemeneti szám műveletét."""
    return func(szam)   # A fenti függvény egy szám műveletét adja vissza.   # A bemeneti számot a megadott függvénnyel dolgozza fel, és az eredményt visszaadja.
sz1 = muvelet(negyzet, 4)   # A sz1 változó a negyzet függvény 4-es bemeneti értékének eredményét tárolja.
sz2 = muvelet(gyök, 16)   # A sz2 változó a gyök függvény 16-os bemeneti értékének eredményét tárolja.  
sz3 = muvelet(abszolut, -10)   # A sz3 változó az abszolut függvény -10-es bemeneti értékének eredményét tárolja.

print(sz1)   # Kiírja a sz1 változó értékét, ami a 4 négyzete.
print(sz2)   # Kiírja a sz2 változó értékét, ami a 16 gyöke.
print(sz3)   # Kiírja a sz3 változó értékét, ami a -10 abszolút értéke.
print("A negyzet:", sz1)   # Kiírja a sz1 változó értékét, ami a 4 négyzete.
print("A gyok:", sz2)   # Kiírja a sz2 változó értékét, ami a 16 gyöke.
print("Az abszolut:", sz3)   # Kiírja a sz3 változó értékét, ami a -10 abszolút értéke.