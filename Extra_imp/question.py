# Create a generator that yields squares of numbers 1–N.
# Wrap it in a decorator that prints execution time.
"""
def from_1_to(n):
    for i in range(1, n+1):
        yield i*i

x = int(input("enter a number "))
gen = from_1_to(x)

print(next(gen)) 
print(next(gen)) 
print(next(gen))        

for i in gen:
    print(i)


import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        func(*args, **kwargs)
        print("Time taken by ", func.__name__ ,start-time.time(),'sec')
    return wrapper    


@timer
def greet():
    time.sleep(1)
    print("Hello Jhanti ")

@timer
def power(a,b):
    time.sleep(1)
    print(a**b)


greet()
power(2,3)     

"""




# Write a function to find the most frequent element in a list WITHOUT using built-ins like Counter.
numbers = [1,2,3,4,2,3,4,5,2]

count = {}
for num in numbers:
    if num in count:
        count[num] += 1
    else:
        count[num] = 1

print(count)     

maxcount = 0
for key, value in count.items():
    if value> maxcount:
        maxcount = value
        
keys = (k for k, v in count.items() if v == maxcount)
print(tuple(keys), "Max frequency is",maxcount)



# divide by 6
def divide_by_6(n):
   return n % 6 == 0

print(divide_by_6(12))   



