
# ==================== ARITHMETIC OPERATORS ====================

# + : Addition Operator
# It is used to add two values.

a = 45 + 4.5             # Adds integer and float
b = True + False         # True = 1 and False = 0, so result is 1
c = 4+5j + 6+7j          # Adds complex numbers (evaluated from left to right)
#d = None + 5            # Error: None cannot be added to an integer
e = [1,2,3] + [4,5,6]   # Joins two lists (concatenation)
f = (1,2,3) + (4,5,6)   # Joins two tuples
g = 'rak' + 'esh'        # Joins two strings
#h = range(1,4) + range(4,7)  # Error: range objects do not support +
#i = {1,2,3} + {4,5,5}        # Error: sets do not support +
#j = {1:'a', 2:'b'} + {3:'c', 4:'d'}  # Error: dictionaries do not support +
#k = [1,2,3] + (1,2,3)      # Error: list and tuple cannot be concatenated
#l = [1,2,3] + 'rak'         # Error: list and string cannot be concatenated

print(a)       # Prints 49.5
print(b)       # Prints 1
print(c)       # Prints (10+12j)
#print(d)
print(e)       # Prints [1, 2, 3, 4, 5, 6]
print(f)       # Prints (1, 2, 3, 4, 5, 6)
print(g)       # Prints rakesh
#print(h)
#print(i)
#print(j)
#print(k)
#print(l)


# - : Subtraction Operator
# It is used to subtract one value from another.

a = 45 - 5.5           # Subtracts float from integer
b = 4+5j - 3+2j        # Evaluated as (4+5j)-3+2j, result is (1+7j)
c = True - False       # True = 1 and False = 0, so result is 1
#d = [1,2,3] - [2,3]   # Error: lists do not support subtraction
#e = (1,2,3) - (2,3)   # Error: tuples do not support subtraction
f = {1,2,3,4} - {2,1}  # Removes elements 2 and 1 from the first set
#g = {1:'a', 2:'b', 3:'c'} - {2:'b', 3:'c'}  # Error: dictionaries do not support subtraction

print(a)       # Prints 39.5
print(b)       # Prints (1+7j)
print(c)       # Prints 1
#print(d)
#print(e)
print(f)       # Prints {3, 4}; set display order may vary
##print(g)


# * : Multiplication Operator
# It is used to multiply two values.
# It can also repeat strings, lists and tuples using an integer.

a = 4 * 5.4             # Multiplies integer and float
b = True * False        # True = 1 and False = 0, so result is 0
c = (4+5j) * (3+2j)     # Multiplies two complex numbers
#d = [1,2,3] * (2,3)    # Error: repetition count must be an integer
e = [1,2,3] * 3         # Repeats the list three times
#f = [1,2,3] * 3.0      # Error: repetition count cannot be a float
g = (1,2,3) * 3         # Repeats the tuple three times
h = 'rakesh' * 3        # Repeats the string three times
#i = {1,2,3} * 3        # Error: sets do not support repetition
#j = {1:'a', 2:'b', 3:'c'} * 3  # Error: dictionaries do not support repetition

k = [1,2,3]             # Creates a list
l = range(1,2,3)        # Creates a range: start=1, stop=2, step=3
m = (4,5,6)             # Creates a tuple

print(a)       # Prints 21.6
print(b)       # Prints 0
print(c)       # Prints (2+23j)
#print(d)
print(e)       # Prints [1, 2, 3, 1, 2, 3, 1, 2, 3]
#print(f)      # f is commented, so it is not created
print(g)       # Prints (1, 2, 3, 1, 2, 3, 1, 2, 3)
print(h)       # Prints rakeshrakeshrakesh
#print(i)
#print(j)

print(*k)      # * unpacks the list and prints its elements separately
print(*l)      # Unpacks the range; prints 1 because stop value 2 is excluded
print(*m)      # Unpacks the tuple and prints its elements separately


# ** : Power Operator
# It is used to calculate the power of a number.

a = 5 ** 2              # 5 raised to the power 2 = 25
b = 3 ** 2.3            # 3 raised to the power 2.3
c = (3+4j) ** (1+2j)    # Calculates the power of a complex number

print(a)
print(b)
print(c)


# / : Division Operator
# It divides one number by another.
# It returns a float result.

a = 5 / 2
print(a)       # Prints 2.5


# // : Floor Division Operator
# It divides and returns the floor value.
# For negative numbers, it rounds towards negative infinity.

a = 5 // 2
print(a)       # Prints 2

a = 5.5 // 2
print(a)       # Prints 2.0


# % : Modulus Operator
# It returns the remainder after division.

a = 5 % 2
print(a)       # Prints 1


# ==================== RELATIONAL OPERATORS ====================

# Relational operators compare two values.
# They return either True or False.

print(5 == 6.5)             # False: values are not equal
print(1 == True)            # True: 1 is equal to True
print(2 == None)            # False: 2 is not equal to None
print(4+5j == 4+6j)         # False: imaginary parts are different

print(5 > 6.5)              # False: 5 is not greater than 6.5
print(1 > True)             # False: 1 and True both have value 1
#print(2 > None)            # Error: None cannot be compared using >
#print(4+5j > 3+2j)         # Error: complex numbers do not support ordering comparisons

print([1,2,3] == [1,2,4])  # False: list elements are different
print([1,2,3] > [1,3,4])   # False: lists are compared element by element
print((1,2,3) > (1,3,4))   # False: tuples are compared element by element

print({1,2,3} > {1,2})     # True: first set is a proper superset of second set

# print({1:2, 2:3} > {3:4, 4:5})  # Error: dictionaries do not support ordering comparisons

print({1:2, 2:3} == {1:2, 2:3})  # True: dictionary contents are equal
print([1,2,3] == (1,2,3))       # False: list and tuple are different types
#print([1,2,3] > (1,2,3))       # Error: list and tuple cannot be ordered against each other


# ==================== TRUE OR FALSE ====================

# bool() converts a value into True or False.
# Empty values and zero are False.
# Non-empty values and non-zero numbers are True.

print(bool(0))       # False: zero
print(bool(4.5))     # True: non-zero number
print(bool(''))      # False: empty string
print(bool('r'))     # True: non-empty string
print(bool([]))      # False: empty list
print(bool([1]))     # True: non-empty list
print(bool(None))    # False: None represents no value

print()
print()


# ==================== LOGICAL OPERATORS ====================

# and : Returns the first falsy value.
# If all values are truthy, it returns the last value.

print( 4 and 0 and 6 )   # 0: first falsy value
print( 4 and 1 and 6 )   # 6: all values are truthy, so returns last value

# or : Returns the first truthy value.
# If all values are falsy, it returns the last value.

print( 4 or 0 or 6)      # 4: first truthy value
print(0 or '' or [])     # []: all values are falsy

# Mixed logical operators
# and has higher precedence than or.

print(4 or 0 and 6)      # 4: first evaluates 0 and 6, then 4 or 0

# not : Reverses the Boolean value.
# True becomes False and False becomes True.

print(not False)         # True
print(not True)          # False


# ==================== ASSIGNMENT OPERATORS ====================

# Assignment operators update the existing value of a variable.

a = 10       # Assigns 10 to a

a += 20      # Same as a = a + 20; a becomes 30
a -= 10      # Same as a = a - 10; a becomes 20
a *= 2       # Same as a = a * 2; a becomes 40
a **= 2     # Same as a = a ** 2; a becomes 1600
a /= 2       # Same as a = a / 2; a becomes 800.0
a //= 3      # Same as a = a // 3; a becomes 266.0
a %= 3       # Same as a = a % 3; a becomes 2.0

print(a)     # Prints 2.0


# ==================== IDENTITY OPERATORS ====================

# is : Checks whether two variables refer to the same object in memory.
# is not : Checks whether two variables refer to different objects.
# Identity is different from ==, which compares values.

a = 34
b = 34
print(a is b)       # May be True because Python can reuse small integer objects

a = 3+4j
b = 3+4j
print(a is b)       # Depends on object creation and Python implementation

a = [1,2,3]
b = [1,2,3]
print(a is b)       # False: two separate list objects

a = 'rakesh'
b = 'rakesh'
print(a is b)       # May be True because Python can reuse string objects

a = range(1,4)
b = range(1,4)
print(a is b)       # False: two separate range objects

a = (1,2,3)
b = (1,2,3)
print(a is b)       # May depend on Python's object reuse and optimization

a = {1,2,3}
b = {1,2,3}
print(a is b)       # False: two separate set objects

print()
print()


# ==================== MEMBERSHIP OPERATORS ====================

# in : Checks whether an element is present in a collection.
# not in : Checks whether an element is not present in a collection.

a = [1,2,3,4]                  # List
b = {1,2,3,4}                  # Set
c = 'rakesh'                   # String
d = (1,2,3,4)                  # Tuple
e = {1:'a', 2:'b', 3:'c'}      # Dictionary
f = range(1,4)                 # Range containing 1, 2, 3

print(5 in a)       # False: 5 is not present in the list
print(3 in b)       # True: 3 is present in the set
print('r' in c)     # True: r is present in the string
print(4 in d)       # True: 4 is present in the tuple

print('b' in e)     # False: dictionary membership checks keys, not values
print(3 in e)       # True: 3 is a dictionary key
print(4 in f)       # False: stop value 4 is excluded from range


# ==================== WALRUS OPERATOR ====================

# := is called the Walrus operator or assignment expression.
# It assigns a value to a variable and also returns that value.

# print(a = 4)      # Error: assignment cannot be used like this inside print()

print(a := 4)       # Assigns 4 to a and prints 4
print(a)            # Prints the assigned value 4


# ==================== TERNARY OPERATOR ====================

# Ternary operator is a short form of if-else.
# Syntax: value_if_true if condition else value_if_false

a = 5 if 10 > 20 else 6
# Condition 10 > 20 is False, so a gets the value 6

print(a)            # Prints 6

a = [1,2,3] if 5 < 10 else (1,2,3)
# Condition 5 < 10 is True, so a gets the list [1,2,3]

print(a)            # Prints [1, 2, 3]
