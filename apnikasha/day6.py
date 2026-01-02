print("we are going to learn functions and recursion")

# average of 3 numbers

def average_num(a,b,c):
    sum = (a+b+c)/3
    return sum

avg = average_num(5,4,6)
print("Average of three " , avg) # 5.0

# Default parameter (product of 2 nos)

def prod_num(a, b=4):
    return a*b

product = prod_num(5)
print("Product of two numbers ", product)

#WAF to print the length of a list. (list is the parameter)

def list_length(lists):
    print(len(lists))

list_length([1,2,3,4,5,6,7])    # 7

# WAF to print the elements of a list in a single line. (list is the parameter)
# approach 1
def dispaly_list(lists):
    print(lists)

dispaly_list([1,2,3,4,5])  

# approach 2
def dispaly_list_single_line(lists):
    for item in lists:
        print(item , end=" ")
    print()    

dispaly_list_single_line([2,4,5,6,8])    

# WAF to find the factorial of n. (n is the parameter)

def factorial(n):
    i = 1
    fact = 1
    while i <= n:
        fact = fact * i
        i += 1
    return fact

factorial = factorial(5)
print("Factorial of a number " , factorial)        

# WAF to convert USD to INR.
def convert_currency(curr):
    curr = curr.replace('$','₹')
    print(curr)

convert_currency("$100")

# WAF which takes input n and if n is odd print "odd" else "even"

def odd_even(n):
    if(n%2 == 0):
        print("Even")
    else:
        print("odd")    

n = int(input("Enter a number "))
odd_even(n)

# Recursion

def show(n):
    if( n == 0):
        return
    print(n)
    show(n-1)

show(5)        