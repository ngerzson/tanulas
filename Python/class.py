class Szemely:
    def __init__(self, nev, kor):
        self.nev = nev
        self.kor = kor

    def bemutatkozik(self):
        print(f"Szia, a nevem {self.nev} es {self.kor} eves vagyok.")

sz1 = Szemely("Anna", 25)
sz2 = Szemely("Bela", 30)   
sz3 = Szemely("Karoly", 40)
sz4 = Szemely("Zoltan", 50)
sz5 = Szemely("Erika", 35)
print(sz1.nev, sz1.kor)
sz1.bemutatkozik()