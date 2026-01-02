# variables

#name = "Rajat"
#age = 28
#marks = 98.5
#is_eligible = True
#print("My name is " + name + " and my age is " + str(age) + " and I got " + str(marks) + " and eligible to join air force " + str(is_eligible))

# input from user

#name = input("What is your country name ")
#print(name)
#pin = input("what is your country pin code ")
#print(pin)

#Type conversion (By default input() will give String as output

#old_age = input("Enter your age ")
#print(old_age);
#new_age = old_age + 2; # TypeError: can only concatenate str (not "int") to str
#new_age = int(old_age) + 2
#print(new_age)

# float(), bool(), str(), int()
#sum of two numbers
#first_num = input("Enter first Number : ")
#second_num = input("Enter Second Number : ")

#sum = float(first_num) + float(second_num)
#print("Sum of two number is " + str(sum))

# input() - to take multiple value using .split()

a,b,c = input("Enter three values ").split()
a = int(a)
b = int(b)
c = int(c)
sum = a + b + c
print("sum of three number are ", sum)

