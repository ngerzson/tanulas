from car import Car 
car_1 = Car('Toyota', 'Escape', 2015, 'White') # type: ignore
car_2 = Car('Honda', 'Tucson', 2016, 'Black') # type: ignore
car_1.drive() # type: ignore
car_2.stop() # type: ignore 
car_3 = Car('Ford', 'Focus', 2017, 'Red') # type: ignore
car_3.drive()
car_3.stop()

