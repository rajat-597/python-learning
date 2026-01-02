"""
try:
    number = int(input("Enter a number "))
    result = 10/number
except ValueError:
    print("Invalid input, please enter the value! ")  
except ZeroDivisionError:   
    print("Cannot divide by zero ")
except Exception as e:
    print("Error occured ", e)    
else:
    print("The result is ", result)
finally:
    print("Well done, close the resources ")           


"""

# custom exception
class InvalidAgeError(Exception):
    def __init__(self, age, message = "Age must be 18 or more to eligible for votes "):
        self.age = age
        self.message = message
        super().__init__(self.message)


def register_user(age):
    if age<18 :
        raise InvalidAgeError(age, "you are underage")
    else:
        print("you are eligible to votes ")  


try:
    user_age = int(input("Enter your age "))
    register_user(user_age)
except InvalidAgeError as e:
    print(f"Registration failed : {e.message} , (your age {e.age})")   
finally:
    print("Thanks for enquiry")               