# abstraction
from abc import ABC, abstractmethod
class Greet(ABC):
    @property
    @abstractmethod
    def say_hello(self):
        pass

    def greet_formally(self,name):
        self.name = name
        return f"Good Morning {self.name}"  

class English(Greet):
    @property
    def say_hello(self):
        return "Hello All"

en = English()
#print(en.say_hello()) 
print(en.say_hello)
print(en.greet_formally("rajat"))                 