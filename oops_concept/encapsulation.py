class Dog:
    def __init__(self, name, breed, age):
        self.name = name  # Public attribute
        self._breed = breed  # Protected attribute
        self.__age = age  # Private attribute

    # Public method
    
    def get_info(self):
        return f"Name: {self.name}, Breed: {self._breed}, Age: {self.__age}"

    # Getter and Setter for private attribute
    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age!")

# Example Usage
dog = Dog("Buddy", "Labrador", 3)

print(dog.get_info()) # Name: Buddy, Breed: Labrador, Age: 3

# Accessing public member
print(dog.name)  # Accessible # Buddy

# Accessing protected member
print(dog._breed)  # Accessible but discouraged outside the class # Labradog

# Accessing private member using getter
print(dog.get_age()) # 3

# Modifying private member using setter
dog.set_age(5)
print(dog.get_info()) #Name: Buddy, Breed: Labrador, Age: 5