from abc import ABC, abstractmethod

# Abstract Class (Abstraction)
class Vehicle (ABC):
    def __init__(self, brand, speed):
        self.brand = brand
        self._speed = speed     # Encapsulation (private attribute)
        
    # Getter Method
    def get_speed(self):
        return self._speed
    
    #Setter Method
    def set_speed(self, speed):
        if speed >= 0:
            self._speed = speed
        else:
            print("Speed cannot be negative!")
            
    @abstractmethod
    def move(self):
        pass
        
        