#shallow copy
import copy

list1 = [[1,2],[3,4]]
list2 = copy.copy(list1)

print("Before change list1 ", list1) # [[1, 2], [3, 4]]
print("Before change list2 ", list2) # [[1, 2], [3, 4]]

list2[0][0] = 10

print("After change list1 ", list1) # [[10, 2], [3, 4]]
print("After change list2 ", list2) # [[10, 2], [3, 4]]

# Deep copy
list1 = [[1,2],[3,4]]
list2 = copy.deepcopy(list1)

print("Before change list1 ", list1) # [[1, 2], [3, 4]]
print("Before change list2 ", list2) # [[1, 2], [3, 4]]

list2[0][0] = 10

print("After change list1 ", list1) # [[1, 2], [3, 4]]
print("After change list2 ", list2) # [[10, 2], [3, 4]]

# yield 
def generate_number():
    for i in range(1,6):
        yield i

gen = generate_number()
print(next(gen)) # 1
print(next(gen)) # 2
print(next(gen)) # 3   

for i in gen:
    print(i)