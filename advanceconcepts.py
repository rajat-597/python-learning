# iteration
"""
L = [1,2,3,4,5]
for i in L :
    print(i)

import sys
print(sys.getsizeof(L))

# iterator 
L1 = [x for x in range(1,10000)] # list is iterable
#for i in L1:
#    print(L1)

print(sys.getsizeof(L1)/1024) # 83.17 

x = range(1,10000) # here range is iterator
print(sys.getsizeof(x)/1024) # 0.046875

# to check whether list, range, tuple, set, dictionary are iterator or iterable
# Note if dir(ele) contains only iter(), it is iterable and if dir(ele) contains both iter() and next() it is iterator
tup = (2,3,4,5,6)
print(dir(tup)) # tup is iterable

r = range(1,10)
print(dir(r))

"""

"""
# generators

def count_up_to(n):
    print("Start counting ") # 1. Start counting 
    for i in range(1, n+1):
        yield i
    print("Done ") # last print Done

gen = count_up_to(5)
print(gen) # it gives generator object

print(next(gen)) # 1
print(next(gen)) # 2
print(next(gen)) # 3

# even if we use loop now to iterate it will give value from we have left
for i in gen:
    print(i) # 4 # 5


# next(gen)  # StopIteration, if element is completed and then still we are trying to fetch it will be stopIteration

# creating generator using generator expression
gen = (x * x for x in range(5))
print(gen)         # <generator object ...>
print(next(gen))   # 0
print(next(gen))   # 1
print(list(gen))   # [4, 9, 16]

# print square of a number using generators
def square(n):
    for i in range(1, n+1):
        yield i*i

gen = square(10)   
print(next(gen)) # 1
print(next(gen)) # 4
print(next(gen)) # 9

for i in gen:
    print(i) # 16 25 36 49 64 81 100

"""

# decorators

"""
def my_decorators(func):
    def wrapper():
        print("************************************")
        func()
        print("************************************")
    return wrapper

def greet():
    print("Hello World")

a = my_decorators(greet)   
a()     

@my_decorators
def display():
    print("python")

display()

"""

# example 2 - we need to find each function execution time
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time() # will give current time
        func(*args, **kwargs)
        print("time taken by ", func.__name__, time.time()-start, 'secs' )
    return wrapper    

@timer
def greet():
    print("Good Evening Team")
    time.sleep(1)

@timer
def square(n):
    time.sleep(1)
    print(n**n)

@timer
def power(a,b):
    time.sleep(1)
    print(a**b)


square(3)
greet()
power(3,4)