# lambda

#sqaure of a number
def square(n):
    return n*n

print(square(5))  # 25 

square = lambda x : x * x
print(square(5)) # 25

# add two number
add = lambda x,y : x+y
print(add(5,4)) # 9

# check if num is even or odd
num = lambda n: 'Even' if n%2 == 0 else 'Odd'
print(num(5)) # odd

# get fruits where name starts with a
f = lambda fruits : fruits[0] == 'a'
print(f("apple")) # true

# map() (find square of lists using normal function)

def sqr(n):
    return n*n

li = [2,3,4,5,6]
sqaure = map(sqr, li)
print(list(sqaure)) # [4, 9, 16, 25, 36]

square = list(map(lambda x : x*x , li))
print(square) # [4, 9, 16, 25, 36]

# working with two lists
a = [1, 2, 3]
b = [10, 20, 30]

result = map(lambda x, y: x + y, a, b)
print(list(result)) # [11, 22, 33]

# filter() 
# find odd and even using normal function

def even_odd(n):
    return n%2 != 0

lists = [1,2,3,4,5,6,5,7]
res = filter(even_odd, lists)    
print(list(res)) # [1, 3, 5, 5, 7]

even = filter(lambda n : n%2 == 0, lists)
print(list(even)) # [2, 4, 6]

# reduce
from functools import reduce

numbers = [3,5,7,8,5,9,4]
total_sum = reduce(lambda x,y: x + y, numbers)
print(total_sum) # 41

max_num = reduce(lambda a,b : a if a>b else b, numbers)
min_num = reduce(lambda a,b : a if a<b else b, numbers)
print("Max number ", max_num) # Max number  9
print("Min Number ", min_num) # Min Number  3

""" More practice programs on higher order map from geeksforgeeks """
# Converting strings to Uppercase
fruits = ['apple', 'banana', 'cherry']

res = map(str.upper, fruits)
print(list(res)) # ['APPLE', 'BANANA', 'CHERRY']

res1 = map(str.title, fruits)
print(list(res1)) # ['Apple', 'Banana', 'Cherry']

res2 = map(str.swapcase, fruits)
print(list(res2)) # ['APPLE', 'BANANA', 'CHERRY']

res3 = filter(lambda f : f.startswith('a'), fruits)
print(list(res3))


# Extracting first character from strings
words = ['apple', 'banana', 'cherry']

first_char = map(lambda ch : ch[0], words)
print(list(first_char)) # ['a', 'b', 'c']

# Removing whiteSpaces
s1 = ['  hello  ', '  world ', ' python  ']

remove_whitespace = map(lambda s : s.strip(), s1 )
remove_whitespace_01 = map(str.strip, s1)
print(list(remove_whitespace)) # ['hello', 'world', 'python']
print(list(remove_whitespace_01)) # ['hello', 'world', 'python']

# Calculate fahrenheit from celsius

celsius = [0, 20, 37, 100]
fahrenheit = map(lambda c: (c * 9/5) + 32, celsius)
print(list(fahrenheit))

""" More practice programs on higher order filter from geeksforgeeks """

# first get even numbers from a list and then double them.

a = [1, 2, 3, 4, 5, 6]
b = filter(lambda x : x % 2 == 0, a)
c = map(lambda y : y+y, b)

print(list(c)) #[4, 8, 12]

# keep only words that have more than 5 letters from a list of fruits.
a = ["apple", "banana", "cherry", "kiwi", "grape"]
res3 = filter(lambda s : len(s) > 5 , a)
print(list(res3)) # ['banana', 'cherry']

# This code uses filter() with None as the function to remove all falsy values (like empty strings, None and 0) from a list.
L = ["apple", "", None, "banana", 0, "cherry"]
res4 = filter(None, L)
print(list(res4)) # ['apple', 'banana', 'cherry']

""" More practice programs on higher order reduce from geeksforgeeks """

# Using reduce() with operator Module  
import functools
import operator

a = [1, 3, 5, 6, 2]
print("Add ", reduce(operator.add, a)) # 17
print("mul ", reduce(operator.mul, a)) # mul 180
print("String concat ", reduce(operator.add, ["geeks", "for", "geeks"])) # String concat  geeksforgeeks

# using initializer add
c = [1, 3, 5, 6, 2]
res5 = reduce(lambda x,y : x+y , c, 5)
print(res5) # 22

# use of accumulator
from itertools import accumulate
from operator import add

d = [1, 3, 5, 6, 2]

res6 = accumulate(d, add)
print(list(res6)) # [1, 4, 9, 15, 17]



#Option 1: Square each element first using map(), then sum using reduce():
#square_sum = reduce(lambda x, y: x + y, map(lambda n: n**2, nums))
.__doc__