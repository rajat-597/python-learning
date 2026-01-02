def greet(name):
    """ here we are using this function for greeting"""
    return f"Hello, {name}"


print(greet("rajat"))
print(greet.__doc__)
help(greet)


# scope

x = 10

def test():
    global x
    y = 5
    print(x,y)
    x = x + 5
    print(x)

test()
print(x)
# print(y) # NameError: name 'y' is not defined

"""
# input() taking multiple arguments from the users

a,b,c = input().split(",")
sum = int(a+b+c)
print("Sum of three number is ", sum) # 203040

"""
str = "terrorist"
print(str)
del str
print(str)