
print("we are learning list and tuple in day 3")

# WAP to ask the user to enter names of their 3 favorite movies & store them in a list
"""
movie1 = input("Enter first movie name ")
movie2 = input("Enter second movie name ")
movie3 = input("Enter third movie name ")

#movies = [movie1, movie2, movie3]

movies = []
movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print(movies)

"""

# WAP to check if a list contains a palindrome of elements.

element = [1,"abc","abc", 2]

new_element = element.copy()
new_element.reverse()

print(new_element)

if(new_element == element):
    print("The list is paliandrome ")
else:
    print("The list is not paliandrome")    

# WAP to count the number of students with the “A” grade in the following tuple.

tup = ("C","D","A","A" ,"B", "B", "A")
print(tup.count("A")) # 3

# Store the above values in a list & sort them from “A” to “D”

grade = ["C","D","A","A" ,"B", "B", "A"]
grade.sort()
print(grade)

   
