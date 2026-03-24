from abc import ABC, abstractmethod
from enum import Enum

# ----- Dependency Inversion -----
# High level modules should not depend directly on low-level modules. Both should depend on abstractions.
class Switchable(ABC):
    @abstractmethod
    def turn_on(self):
        pass
    
    @abstractmethod
    def turn_off(self):
        pass
    

class LightBulb(Switchable):
    def turn_on(self):
        print('Light bulb turned--- on!')
    
    def turn_off(self):
        print('Light bulb turned--- off!')
    

class ElectricPowerSwitch:
    def __init__(self, client: Switchable):
        self.client = client
        self.on = False
    
    def press(self):
        if self.on:
            self.client.turn_off()
            self.on = False
        else:
            self.client.turn_on()
            self.on = True

# s = Switchable()          
l = LightBulb()
switch = ElectricPowerSwitch(l)
switch.press()




# ---- Interface Segregation ----
# Clients should not depend on methods they do not use
class Phone(ABC):
    @abstractmethod
    def voice(self):
        pass

class Text(ABC):
    @abstractmethod
    def text_meessage(self):
        pass

class Camera(ABC):
    @abstractmethod
    def photo(self):
        pass
    
class BestMobilePhone(Phone, Text, Camera):
    def voice(self):
        pass
    
    def text_meessage(self):
        pass
    
    def photo(self):
        pass
    
class OldMobilePhone(Phone, Text):
    def voice(self):
        return super().voice()
    
    def text_meessage(self):
        return super().text_meessage()
    
class PagerPhone(Text):
    def text_meessage(self):
        return super().text_meessage()


# ---- Liskov Substitution ----
# A derived class can accume the place of the super class when needed and everything should work well.

# class KitchenAppliance():
#     def on():
#         pass
    
#     def off():
#         pass
    

# class KitchenApplianceWithTemp(KitchenAppliance):
#     def set_temperature():
#         pass
    
    
# class Toaster(KitchenApplianceWithTemp):
#     def on():
#         pass
    
#     def off():
#         pass
    
#     def set_temperature():
#         pass
   
# class Juiice(KitchenAppliance):
#     def on():
#         pass
    
#     def off():
#         pass
