
class Dog:
    species = "canine"
    def __init__(self, name, age):
        self.name = name
        self.age = age


# creating objects
dog1 = Dog("Alex", 10)
dog2 = Dog("Elli", 8)

# Access variables
print(dog1.name) # Alex
print(dog2.name) # Elli
print(Dog.species) # canine

# modifying variables
dog2.name = "Bruno"
print(dog1.name) # Alex
print(dog2.name) # Bruno

Dog.species = "feline"
print(dog2.species) # feline 

# Note dog1.species = "feline" (You’re not changing the class attribute. only specific instances we are changing)

