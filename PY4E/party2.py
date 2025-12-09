class PartyAnimal:  # class PartyAnimal(object):  # Python 2.7  # class PartyAnimal:  # Python 3.0  # class PartyAnimal(object):  # Python 2.7
  def __init__(self):    # Constructor
      self.x = 0  # self.x is an instance variable
  def party(self) : # Method
     self.x = self.x + 1  # self.x is an instance variable
     print("So far",self.x)   # self.x is an instance variable

an = PartyAnimal()
an.party()
an.party()
an.party()
