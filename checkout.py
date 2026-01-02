from enum import nonmember

print("We will study in details about List, tuples, set and function in this section")

#List []

#fruits = ["mango", "banana", "apple", "grapes", "guava"]

#fav_fruits = fruits[0]
#print(fav_fruits)
#print(fruits[5])  # IndexError: list index out of range
#print(fruits[-2]) # grapes

#fruits.append("cherry")
#print(fruits) # ['mango', 'banana', 'apple', 'grapes', 'guava', 'cherry']

#fruits.insert(2,"strawberry")
#print(fruits) # ['mango', 'banana', 'strawberry', 'apple', 'grapes', 'guava', 'cherry']

#fruits.extend(["kiwi", "melon","mango"])
#print(fruits) # ['mango', 'banana', 'strawberry', 'apple', 'grapes', 'guava', 'cherry', 'kiwi', 'melon']

#fruits.remove("mango")
#print(fruits) # ['mango', 'banana', 'strawberry', 'apple', 'grapes', 'guava', 'cherry', 'melon']

#print(fruits.remove("mango")) # none
#print(fruits.pop(4)) # grapes

#print(fruits.index("apple")) # 2
#print(fruits.count("cherry")) # 1

#fruits.sort()
#print(fruits) # ['apple', 'banana', 'cherry', 'grapes', 'kiwi', 'melon', 'strawberry']

#fruits.reverse()
#print(fruits) # ['strawberry', 'melon', 'kiwi', 'grapes', 'cherry', 'banana', 'apple']
#print(fruits.sort()) # None
#print(fruits.reverse()) # None

# tuple
# marks = (94,95,98,94,97)

#marks[1] = 96
#print(marks) # TypeError: 'tuple' object does not support item assignment

#print(marks.index(98)) # 2
#print(marks.count(94)) # 2

#sets
#numbers = {1,2,3,4,5,6,7,6}
#numbers.add(8)
#print(numbers) # {1, 2, 3, 4, 5, 6, 7, 8}

#numbers.remove(5)
#print(numbers) # {1, 2, 3, 4, 6, 7, 8}

#numbers.pop()
#print(numbers) # {2, 3, 4, 6, 7, 8} it will remove first element

#numbers.clear()
# print(numbers())  # set()
# print(numbers.clear())  #None

#for num in numbers:
#    print(num)

#Dictionary
#person = {
#    "name" : "Rajat",
#    "id" : 101,
#    "domain" : "QA",
#    "company" : "Mindfire solutions",
#    "DOJ" : "15-09-2025"
#}

#print(person.get("name")) # Rajat
#print(person["domain"]) # QA

#print(person.keys()) # dict_keys(['name', 'id', 'domain', 'company', 'DOJ'])
#print(person.values()) # dict_values(['Rajat', 101, 'QA', 'Mindfire solutions', '15-09-2025'])
#print(person.items()) # dict_items([('name', 'Rajat'), ('id', 101), ('domain', 'QA'), ('company', 'Mindfire solutions'), ('DOJ', '15-09-2025')])

#person.update({"location" : "BBSR"})
#print(person) # {'name': 'Rajat', 'id': 101, 'domain': 'QA', 'company': 'Mindfire solutions', 'DOJ': '15-09-2025', 'location': 'BBSR'}

#person.update({"company" : "Mindfire LLP"})
#print(person) # {'name': 'Rajat', 'id': 101, 'domain': 'QA', 'company': 'Mindfire LLP', 'DOJ': '15-09-2025', 'location': 'BBSR'}

#print(person.pop("DOJ")) # 15-09-2025
#person.pop("DOJ")
#print(person) #{'name': 'Rajat', 'id': 101, 'domain': 'QA', 'company': 'Mindfire LLP', 'location': 'BBSR'}

#print(person.popitem()) # ('location', 'BBSR')

#print(person.clear()) # None
#person.clear()
#print(person)  # {}

#function
#module function (math, random, string)
#import  math
#print(dir(math)) # ['__doc__', '__loader__', '__name__', '__package__', '__spec__', 'acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt', 'ceil']

#import string
#print(dir(string)) # ['Formatter', 'Template', '_TemplatePattern', '__all__', '__builtins__', '__cached__', '__doc__', '__file__']

#import random
#print(dir(random)) # ['BPF', 'LOG4', 'NV_MAGICCONST', 'RECIP_BPF', 'Random', 'SG_MAGICCONST']

#from math import sqrt
#print(sqrt(16)) #4.0


#operator = input("Enter the operator to perform operation from(+,-,*,/,%,**) ")

#if operator == '+':
#    print(num1 + num2)
#elif operator == '-':
#    print(num1 - num2)
#elif operator == '*':
#    print(num1 * num2)
#elif operator == '/':
#    print(num1 / num2)
#elif operator == '%':
#    print(num1 % num2)
#elif operator == '**':
#    print(num1 ** num2)
#else:
#    print("Invalid operator")

#range
#numbers = range(10)
#print(numbers) # range(0, 10)

#for num in numbers:
#    print(num)

#loops

#i = 1
#while i<=10:
#    print(i)
#    i +=1

#j = 1
#while j<=5:
#    print(j * '*')
#    j +=1

#k = 5
#while k>=1:
#    print(k * '1')
#    k -= 1


