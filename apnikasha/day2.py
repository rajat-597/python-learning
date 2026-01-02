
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
# conditional based concept 
"""
Grade students based on marks
marks >= 90, grade = "A"
90 > marks >= 80, grade = "B"
80 > marks >= 70, grade = "C"
70 > marks, grade = "D"

"""

"""
marks = int(input("Enter your Marks "))

if marks >= 90:
    grade = "A"
elif(marks >= 80 and marks < 90):
    grade = "B"
elif(marks >= 70 and marks < 80):
    grade = "C"
else:
    grade = "D"

print("Grade of the Student -> ", grade)

"""

# WAP to check input enter by users are even or odd number

"""
num  = int(input("Enter the number "))

if(num % 2 == 0):
    print(num, "is even number")
else:
    print(num, "is odd number")

"""
"""
# WAP to find greatest of 3 nos  7,6,5  6,7,5  5,6,7
a  = int(input("Enter the first number "))
b  = int(input("Enter the second number "))
c  = int(input("Enter the third number "))

if a > b and a > c :
    print(a, "is greatest among 3")
elif b > c :
     print(b, "is greatest among 3")
else: 
     print(c, "is greatest among 3")
     
  """  
# WAP to check if a number is multiple of 7

num1 = int(input("Enter the first number "))

if num1 % 7 == 0:
    print(num1, "is the multiple of 7")
else:
    print(num1, "is not multiple of 7")
       



