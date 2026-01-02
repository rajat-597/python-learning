
# list

"""
# adding element to lists

a = []
a.append(10)
print("After adding 10 " ,a) # After adding 10  [10]

a.insert(0,5)
print("After inserting 5 ", a) # After inserting 5  [5, 10]

a.extend([15,20])
print("After extend[15,20] ", a) # After extend[15,20]  [5, 10, 15, 20]

"""
"""
# Removing element from lists
fruits = ["lichi", "Mango", "banana", "lemon", "watermelon"]

fruits.remove("lemon")
print("After removing lemon ", fruits) # After removing lemon  ['lichi', 'Mango', 'banana', 'watermelon']

popped_ele = fruits.pop(1)
print("popped up element ", popped_ele) # popped up element  Mango
print("After popped up ", fruits) # After popped up  ['lichi', 'banana', 'watermelon']

del fruits[1]
print("After Element deleted ", fruits) # After Element deleted  ['lichi', 'watermelon']

"""

"""
# Access and update element
num = [1,2,3,4,5,7]

print(num[2]) # 3
print(num[::-1]) # [7, 5, 4, 3, 2, 1]

print(num[1:4]) # [2, 3, 4]
print(num[2:]) # [3, 4, 5, 7]

num[5] = 6
print(num) # [1, 2, 3, 4, 5, 6]

"""
"""
# creating list using constructor
a = list((1,2,3, True, "Rajat", 4.0)) # tuple as an input
print(a) # [1, 2, 3, True, 'Rajat', 4.0]

b = list("abc")
print(b) # ['a', 'b', 'c']

c = [0] * 5
print(c) # [0, 0, 0, 0, 0]

"""

# list comprehension
#square = [x*x for x in range(2,11,2)]
#print(square) # [4, 16, 36, 64, 100]

"""
# square each number
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers]
print(squares)

"""
# square each number if even 
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers if n% 2 ==0]
print(squares) # [4, 16]

# Apply transformation
words = ['rajat', 'neha', 'rohan']
upper_words = [w.upper() for w in words]
print(upper_words)

# use if else 
num = [1,2,3,4,5,6,7]
labels = ["Even" if n%2 == 0 else 'odd' for n in num]
print(labels) # ['odd', 'Even', 'odd', 'Even', 'odd', 'Even', 'odd']

# Extract characters from a string

letters = [ch for ch in "python"]
print(letters) # ['p', 'y', 't', 'h', 'o', 'n']

#Nested loops Generate all pairs
colors = ['Red', 'Blue']
objects = ['Car', 'Bike']
pairs = [(c, o) for c in colors for o in objects]
print(pairs) # [('Red', 'Car'), ('Red', 'Bike'), ('Blue', 'Car'), ('Blue', 'Bike')]

# muliple of 10 
value = [num*10 for num in range(1,6)]
print(value) # [10, 20, 30, 40, 50]

matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
print(flat)
