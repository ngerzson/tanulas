class Car: # type: ignore
    def __init__(self, make, model, year, color): # type: ignore
        self.make = make # type: ignore
        self.model = model # type: ignore
        self.year = year # type: ignore
        self.color = color # type: ignore
          
    def drive(self): # type: ignore             
        print('This '+self.model+' is driving') # type: ignore   

    def stop(self): # type: ignore
        print('This '+self.model+' is stopped') # type: ignore    