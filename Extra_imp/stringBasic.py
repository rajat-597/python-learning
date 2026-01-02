"""
print("Rajat " + "Sahoo") # Rajat Sahoo

str = "mindfire solutions LLP pvt lmt company"
len = len(str)
print(len) # 38

print(str.index('i')) # 9
print(str[7]) # e

print(str[3:7]) # dfir 

print(str.endswith("any")) # True

print(str.capitalize()) #Mindfire solutions LLP pvt lmt company

print(str.count('solutions')) # 1

print(str.find('v')) # 24

print(str.replace('e', 'z')) # mindfirz solutions LLP pvt lmt company

"""
"""
# WAP to input user’s first name & print its length.

first_name = input("Enter your First Name ")
length = len(first_name)

print("Length of First Name" , length)

# WAP to find the occurrence of ‘$’ in a String.

str = "$Hello $World"
print(str.count('$')) # 2

"""