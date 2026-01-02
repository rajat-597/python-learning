print("We are going to study file i/o ")

"""

f = open("C:\\Users\\rajats\\Desktop\\JS_Notes\\Quick revison.txt", 'r')

# data = f.read()
# print(data)
first_line = f.readline()
second_line = f.readline()
third_line = f.readline()

print(first_line)

"""
"""
# write operation in file

#f = open("demo.txt", 'w')
#f.write("Hello, I am learning python")

f = open("demo.txt", 'a')
f.write("\n After that will learn selenium Automation")

"""
"""
# Advance concept (r+, w+, a+) not needed for my use
f = open("demo.txt", 'r+')
print(f.read())
f.seek(0)
f.write("Rajat")
print(f.read())

"""

# deleting a file
#import os
#os.remove("demo.txt")

"""
Create a new file “practice.txt” using python. Add the following data in it:
Hi everyone
we are learning File I/O
using Java
I like programming in Java

WAF that replace all occurrences of “java” with “python” in above file.

Search if the word “learning” exists in the file or not.

"""
# f = open("practice.txt", 'w+')
# f.write("Hi everyone\nwe are learning File I/O\nusing Java\nI like programming in Java")
# f.seek(0)
# print(f.read())
#f.close()

"""

def replace_lang(input):
    input = input.replace('Java','python')
    f = open("practice.txt", 'w+')
    f.write(input)
    f.seek(0)
    print(f.read())
    f.seek(0)
    
    if "learning" in f.read():
        print("word found")
    else:
        print("Word not found")    


replace_lang("Hi everyone\nwe are learning File I/O\nusing Java\nI like programming in Java")    

"""
# From a file containing numbers separated by comma, print the count of even numbers.

count = 0
f = open("number.txt", 'r')
data = f.read()
print(type(data))
nums = data.split(",")  # ['1', '2', '3', '4', '5', '6'] converts a single string with commas into a list of substrings.

for value in nums:
    if(int(value) %2 ==0):
        count += 1
print(count)        

