# first get even numbers from a list and then double them.
"""
# Extracting first character from strings
words = ['apple', 'banana', 'cherry']

num = [1,2,3,4,5,6,7,8]
even_no = filter(lambda x : x%2 == 0 , num)
#print(list(a))

double_even_no = map(lambda y : y+y , even_no)
print(list(double_even_no))

first_char = map(lambda s : s[0], words)
print(list(first_char))

input = "abcdef"
h = len(input) // 2
print(h)

"""
d5 = {"name" : "Ram", "id" : 101, "address" : "BBSR"}

for key in d5.keys():
    print(key, end = " ") # name id address
 
print() 

for value in d5.values():
    print(value, end = " ") # Ram 101 BBSR

print()

for key, value in d5.items():
    print(key , value , end = " ") # name Ram id 101 address BBSR


L1 = [x for x in range(1,10000)]
