'''
Topic: Flow Control
Author: Leopoldo Motta
Date: 2026/12/30
Description: Comparators if/else, conditional expressions and loops for/while.
'''


#   Conditional Statements (if / elif / else)
# Used to execute different blocks of code based on the condition value (true or false).

x, y = (2, 3)

if x == y:                                                  # First conditional
    print(f"{x} is equal to {y}")
elif x < y:                                                 # In case the first condition doesn"t pass, second condition activates
    print(f"{x} is less than {y}")
else:                                                       # In case of no conditional pass, then else's block execute
    print(f"{x} is nether equal to nor less than {y} ")


#   Logic Operators (and, or, not)
a, b = (True, False)

# "and" returns True if both values are True
# "or" returns True if one value is True
# "not" inverts a boolean value

print(a and b) #Output: False
print(a or b) #Output: True
print(not a) #Output: False


#   Multiple Comparison Operators
# It's possible to use multiple comparison operators in a single "if"
# In python, it always is read at left to right, so take care with middle reading like 2 > 5 < 6 (which is false)

if 2 < 5 and 5 < 6:
    print("5 is greater than 2 *and* less than 6")

if 2 < 5 < 6: #"and" is working here
    print("5 is greater than 2 *and* less than 6")


#   Ternary Operator
# Basically a one line conditional that returns a value
age = 21

status = "adult" if age >= 18 else "minor"
#     value if true             value if false


#   For Loops
# Runs a block once to each in an interable(list, string, range, dictionary...)

word = "pneumoultramicroscopicossilicovulcanoconiosis"
for letter in word:
    print(letter)

# To run a for loop on an integer sequency to count through, you can use range(start, stop, step)

for i in range(1, 5): # "in" inside a "for" binds each count to the loop variable
    print(i)

# You can use an "else" to in case your "for" has no "break" interruption, executes the "else"

for i in range (1, 5):
    print(i)
    if i > 3:
        print("done and interrupted")
        break # if you comment this break, that else will active on the final
else:
    print("done without interruptions")

#   While loops
# "while" repeats a loop while a condition is True

number = 0
while number < 10:
    number += 1
    print(number)