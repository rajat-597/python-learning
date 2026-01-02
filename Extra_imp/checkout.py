# check if String is Symmetrical or not

s = "abcabc"
half = len(s) //2
if len(s) %2 == 0:
    sym = s[:half] == s[half:]
else:
    sym = s[:half] == s[half+1:]   

if(sym):
    print("The given String is symmetrical ")
else:
    print("the given String is not symmetrical ")    

# appraoch 2 (print("Reverse a String" , s1[::-1]))

str = input("Enter a String ")
i = len(str)-1
rev = ""
while i >=0 :
    rev = rev + str[i]
    i -= 1
print("Reverse of a string ", rev)    


# count vowel or consonants in a string
str1 = input("enter a String ")
vowels = "aeiouAEIOU"
vc = 0
cc = 0
for ch in str1:
    if ch.isalpha():
        if ch in vowels:
            vc += 1
        else:
            cc += 1

print("Count of vowels ", vc)
print("Count of consonants " , cc)

# Remove duplicate characters str4 = "programming"
str2 = input("enter a String ")
result = ""
for ch in str2:
    if ch not in result:
        result = result + ch

print("After removing duplicate ", result)    
  


# Find all unique words in a sentence, s5 = "this is a test this is simple"
s5 = "this is a test this is simple"
words = s5.split()
unique = set(words)
print(unique)
