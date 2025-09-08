# Exercise 2 Tasks Polymorphism
# Creating Classes


class Car:
    def move(self):
        return "The car is driving in the city of Lagos" 
    
class Plane:
    def move(self):
        return "The plane is flying from Lagos to Abuja"
    
class Boat:
    def move(self):
        return "The boat is sailing on the river Niger"
    
class Train:
    def move(self):
        return "The train is moving on the railway track from Lagos to Kano"
    
class Rocket:
    def move(self):
        return "The rocket is moving towards the red sea"
    
class Bicycle:
    def move(self):
        return "The man is padding and moving the bicycle on the road"
    
class Submarine:
    def move(self):
        return "The submarine is diving deep into the ocean" 
    
# Creating Objects & Creating a list

moving_objects = [Car(), Plane(), Boat(), Train(), Rocket(), Bicycle(), Submarine()]

# Printing the results
for objects in moving_objects:
    print(objects.move())                              