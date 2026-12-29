'''
Topic: Basics Python
Author: Leopoldo Motta
Date: 2026-12-29
Description: Basics about variables, strings, data types and methods to manipulate data.
'''
# Note: I already studied phyton before, this initial python docs are a refresher.
# Advice: Some mistakes may slip in, consult official python documentation when in doubt.


#   The classic first code
print("Hello, world!") #Output: Hello, world!


#   Data types
var_string = "This is a string" #text(always between "" or '')
var_integer = 12 #integer numbers
var_float = 1.2 #decimal numbers
var_boolean = True #or False


#   Variables and print
# You can convert value's type using str(), int()...
var_integer = (str(12)) #now this number is a string

# f-string allows you to mix strings with variables and expressions
print(f"Take a look: {var_string}.") #Output: Take a look: This is a string

# Is possible to define data with an input
name = input("What is your name?\nAnswer: ") #Input: Leo (example)
print(f"Nice to meet you, {name}!") #Output: Nice to meet you, Leo


#   Some Methods to strings
# To convert all string's content to Upper_Case or Lower_Case use .lower() or .upper()
caps = "CaPsLoCk"
print(caps.lower()) #Output: CAPSLOCK
print(caps.upper()) #Output: capslock

# To upper_case just the first letter use .capitalize()
print(caps.capitalize()) #Output: Capslock

# To find value's index use .find("value")
# if output is -1, it dind't find
print(caps.find("o")) #Output: 5

# to replace a character or word on a string, use .replace(old, new)
print(caps.replace("LoCk", "lucky")) #Output: CaPslucky

# to remove all spaces before the first charactere, use .strip()
name = "             Ayton Senna"
print(name.strip()) #Output: Ayrton Senna


#   Slice
# index is a number that identifies the exact position of an element. Always starting at 0.
longest_word = "Pneumonoultramicroscopicsilicovolcanoconiosis" #there is 45 letters
#index:         0123456789...                            ...44  there is 45 characteres

print(longest_word[13:24]) #Output: microscopic
# stop index is exclusive (slices 13 through 23)

# Works on sequences (strings, lists, tuples, etc.)
# Negative values index backwards from the end
