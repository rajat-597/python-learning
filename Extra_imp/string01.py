"""
# check if String is Symmetrical or not
s = "abaaba"

half = len(s) // 2

if(len(s) % 2 == 0):
    sym = s[:half] == s[half:]
else:
    sym = s[:half] == s[half+1:]

if(sym):
    print("The given String is symmetrical")
else:
    print("The Given String is not symmetrical ")            
"""

"""
# Reverse a string (Approach 1)

s1 = "Rajat"

rev = ""
i = len(s1)-1
while i>=0:
    rev = rev + s1[i]
    i -= 1
print("Reverse String is ", rev)    

# appraoch 2 (print("Reverse a String" , s1[::-1]))

"""
"""
#check if String is paliandrome or not

s2 = "rajat"

pal = s2 == s2[::-1]
if pal:
    print(f"the given string {s2} is paliandrome")
else:
    print(f"the given string {s2} is not paliandrome")    

"""
"""
# Count the number of characters in a string
s3 = "hello World"
print(f"Number of characters in {s3} is ", len(s3)) # 13

"""

"""
# count vowel or consonants in a string

text = input("Enter a String ")

vowels = "aeiouAEIOU"

vowel = 0
consonant = 0

for char in text:
    if char.isalpha():
        if char in vowels:
            vowel += 1
        else:
            consonant += 1

print(f"Count of vowels in {text} is ",vowel)
print(f"Count of consonants in {text} is ",consonant)

"""

"""
# count frequency of each characters

text1 = input("Enter a String ")

count = {}  # take empty dictionary
for ch in text1:
    if ch in count:
        count[ch] += 1
    else:

        count[ch] = 1

print(f"Frequency of characters in {text1} ", count)

"""
"""
# convert cases
s3 = "python learning"
print(s3.lower()) # python learning
print(s3.upper()) # PYTHON LEARNING
print(s3.title()) # Python Learning
print(s3.swapcase()) # PYTHON LEARNING

"""
"""
# Check if a string is an anagram
str1 = input("Enter first String ")
str2 = input("Enter Second String ")

str1 = str1.replace(" ","").lower()
str2 = str2.replace(" ","").lower()

if sorted(str1) == sorted(str2):
    print("The Strings are anagrams ")
else: 
    print("The Strings are not anagrams ")    

"""
"""
# Remove spaces from a string
text2 = input("Enter a String ")
text = text2.strip().replace(" ", "")
print(f"After removing spaces from {text2}\n",text)

"""

"""
# Find substring in a string
text3 = input("Enter a String ")
ch = input("Enter a substring ")

if ch in text3:
    print(f"{text3} contains {ch}") 
else:
    print(f"{text3} does not contains {ch}")    

"""
"""
# Replace a substring

text4 = input("Enter a string ")
actstr = input("Enter substring to replace ")
newStr = input("Enter substring which will replace ")

print(f"After replacing {actstr} from {text4} with {newStr} ", text4.replace(actstr, newStr))
      
"""
"""
# count words in a string

str3 = "python is a programming language"

words = str3.split(" ")
print(words) # ['python', 'is', 'a', 'programming', 'language']
print("word count is ", len(words)) # 5

"""
"""
# print the longest word in a string

text5 = input("Enter a sentence ")
words = text5.split(" ")
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word

print(f"from {text5} longest words in string are ", longest)        

"""
"""
# Remove duplicate characters

str4 = "programming"

result = ""

for ch in str4:
    if ch not in result:
        result = result + ch

print(f"After removing duplicates from {str4} ", result)        

"""
"""
# Count uppercase, lowercase, digits, and special characters

s4 = "Test@123$Id"
upper = lower = digit = special = 0
for ch in s4:
    if ch.isupper():
        upper +=1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    else:
        special += 1

print("Upper case characters ", upper)  
print("lower case characters ", lower)                    
print("digits characters ", digit)                    
print("special characters ", special)          

"""
"""
# Find all unique words in a sentence
s5 = "this is a test this is simple"

words = s5.split(" ")
unique_word = set(words)
print("Unique words in sentences ", unique_word)

"""
"""
# Find first non-repeating character
s6 = "aabcc"

for ch in s6:
    if s6.count(ch) == 1:
        print(f"first non repeating characters in {s6} ", ch)
        break

"""
"""
# Remove all punctuation from a string
import string

s7 = "Hello, tester! How's it going?"

for p in string.punctuation:
    s7 = s7.replace(p, "")

print("After removing punctuations ", s7)

"""
"""
# check if string contains only digits

str5 = "12345"

print(str5.isdigit())

# Reverse a string but in their own position
str6 = "This is python learning"
words = str6.split(" ")
print(words)
for word in words:
    word = word[::-1]
    print(word.title(), end = " ")

#  Program to sort words based on length

details = input("Enter your name")
words = details.split()
sorted_word = sorted(words, key=len)

for word in sorted_word:
    print(word, end = " ")

"""    

# reverse a sentence without using built in method

str7 = "My name is rajat"

words = str7.split()
result = []
for word in words:
    rev = ""
    for ch in word:
        rev = ch + rev
    result.append(rev)

output = " ".join(result)

print(output)