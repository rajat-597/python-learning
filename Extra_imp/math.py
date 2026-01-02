
"""
import math
print("factorial of 5 is ", math.factorial(5)) # 120

print(math.ceil(4.1)) # 5
print(math.floor(4.7)) # 4
print(math.sqrt(4)) # 2.0
print(math.pow(2,3)) # 8.0
print(math.sin(90)) # 0.89
print(math.tan(0)) # 0.0
print(math.log(10)) # 2.30

"""

import random
#print(random.random()) # 0.12676706948666605
#print(random.randint(1,10)) # random int num b/w 1 to 10 (inclusive both)
#print(random.randrange(1,10,2))  # odd number from 1 to 9 
print(random.uniform(5, 10)) # 9.358967103407812 (from 5 to 10 s)

colors = ["red", "blue", "green", "yellow"]
print(random.choice(colors)) # blue
print(random.sample(colors, 2)) # ['blue', 'green']
random.shuffle(colors)
print(colors) # ['blue', 'green', 'yellow', 'red']

random.seed(10)
print(random.randint(1, 100)) # everytime it will give same results (74)

