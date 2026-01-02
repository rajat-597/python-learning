#compile time polymorphism

class Calculator:
    #def sum(self,a = 1, b =2, *args):
    #   result = a + b
    #    return result + sum(args)

    def sum(self, *args):
        return sum(args)

calc =  Calculator()
print(calc.sum()) # 3
print(calc.sum(2,3)) # 5
print(calc.sum(2,3,6))  # 11     
print(calc.sum(2,3,4,7,9)) # 25            

# Runtime polymorphism(Method overriding)

class Animal:
    def speak(self):
        return "Animal barks"

class Dog(Animal):
    def speak(self):
        return "Dog Barks"

d = Dog()
print(d.speak())   # Dog Barks

# polymophism in built in function
print(len("Hello"))  # String length # 5
print(len([1, 2, 3]))  # List length # 3

print(max(1, 3, 2))  # Maximum of integers # 3
print(max("a", "z", "m"))  # Maximum in strings # "z"

# Polymorphism in Operators (+)

print(5 + 10)  # Integer addition # 15
print("Hello " + "World!")  # String concatenation # Hello World!
print([1, 2] + [3, 4])  # List concatenation # [1, 2, 3, 4]


