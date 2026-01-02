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

# print number from 1 to 100

"""
i = 1
while i<=100 : 
    print(i)
    i +=1

# print number from 100 to 1
j = 100
while j>=1:
    print(j)
    j -=1

"""
# print multiplication table of a number n
"""
n = int(input("Enter a number : "))

k = 1
while k <= 10:
    res = k * n
    print(k, '*' , n ,'=' , res)
    k +=1
"""
# print the element of the following lists using the loops [1,4,9,16,25,36,49,64,81,100]
"""
lists = [1,4,9,16,25,36,49,64,81,100]
n = len(lists)
l = 0
while l < n:
    print(lists[l])
    l += 1

"""
# WAP to search for a number x in given tuple using loop (1,4,9,16,25,36,49,64,81,100)

"""

tup = (1,4,9,16,25,36,49,64,81,100)

x = 36

idx = 0
while idx <= len(tup)-1 :
    if(tup[idx] == x):
        print("Element found at position ", idx)
        break
    else:
        print("finding the element ...")    
    idx += 1

print("We came out of the loops")    

"""

#continue
"""
i = 1
while i<=10 : 
    if(i % 2 == 0):
        i += 1
        continue # skip below lines and go to while
    print(i)
    i += 1
"""    

# for loop
# print the element of the following lists using the loops [1,4,9,16,25,36,49,64,81,100] - suing for loop
"""
elements = [1,4,9,16,25,36,49,64,81,100]

for ele in elements :
    print(ele)
"""
# WAP to search for a number x in given tuple using loop (1,4,9,16,25,36,49,64,81,100)
"""
tuples = (1,4,9,16,25,36,49,64,81,100,36)

y = 36
idx = 0
for tup in tuples:
    if(tup == 36):
        print("Element found at ", idx)
    idx += 1    

"""

# Range
#Print numbers from 1 to 100.
"""
for i in range(1, 101):
    print(i)

#Print numbers from 100 to 1.
for j in range(100,0,-1):
    print(j)


# print multiplication table of a number n.
n = int(input("Enter a number "))
for k in range(1,11):
    print(n , '*' , k , '=', n*k)

"""

# WAP to find the sum of first n numbers. using while loop
"""
n = int(input("Enter a number "))

sum = 0
i = 1
while i <= n:
    sum = sum + i
    i += 1
print("sum of n is ", sum)

"""
# WAP to find the factorial of first n numbers. (using for)

num = int(input("Enter a number "))
mul = 1
for i in range(1, num):
    mul = mul*i
print("factorial of n is ", mul)    