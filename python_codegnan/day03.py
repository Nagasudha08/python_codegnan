#Datatypes(A data type specifies the type of value that a variable can store in Python.)
#Integer(An integer is a whole number that can be positive, negative, or zero. It does not contain decimal values.)
n = 123
print(n)         #123
print(type(n))   #<class 'int'>
#a = 0123       #error (In Python, we cannot directly write an integer with a leading zero)
a = 0b1011
b = 0o761
c = 0xF109
print(a)         #value
print(type(a))   #<class 'int'>
print(b)         #value
print(type(b))   #<class 'int'>
print(c)         #value
print(type(c))   #<class 'int'>

#Float(A float is a data type used to represent numbers that contain decimal points.)
a = 12.34
b = 12.34e2#Uses scientific notation. Here, e2 means multiply by \(10^2\).
c = 12.34e-2#Here, e-2 means divide by \(10^2\).
print(a, type(a))  #12.35 <class 'float'>
print(b, type(b))  #1234.0 <class 'float'>
print(c, type(c))  #0.1234 <class 'float'>

#Complex(A complex number is a number that contains two parts: a real part and an imaginary part.)
a = 3 + 4j#Creates a complex number with real part 3 and imaginary part 4.
b = 0j#Creates a complex number with zero real part and zero imaginary coefficient.
#c = j7    #error Invalid syntax because the imaginary number must have the number before j, such as 7j.
print(a, type(a), type(a.real), type(a.imag))#(3+4j) <class 'complex'> <class 'float'> <class 'float'>
print(b)#0j <class 'complex'> <class 'float'>

#Bool(Boolean is a data type that represents only two values: True and False.)
a = True
b = False
print(type(a))#<class 'bool'>
print(type(b))#<class 'bool'>
c = a + b #1+0
print(c)#1(Boolean arithmetic produces an integer result here, not a Boolean result.)
print(type(c))#<class 'int'>
#NoneType(NoneType represents the absence of a value or a value that is not available.)
a = None
print(a)#None
print(type(a))#<class 'NoneType'>

#List(Lists are written using square brackets [])
a = []
b = list() 
c = [1,2,3,4,5]
#d = list(1,2,3,4,5)   #error python accepts one iterable, not multiple separate values.
e = list((1,2,3,4,5))#[1, 2, 3, 4, 5]converting tuple to list
f = list('rakesh')#list() converts the string into individual characters. Each character becomes a separate list element.
g = list(range(1,6))#converting range to Lists
h = list({1,2,3,4})#converting set to list
i = list({1:'a', 2:'b', 3:'c'})#converting dictionary to list
print(a, type(a))
print(b)
print(c)
#print(d) 
print(e)
print(f)
print(g)
print(h)
print(i)

#Tuple Tuples are written using parentheses ().
a = (1,2,3,4,5)
b = 1,2,3,4 #Python automatically considers comma-separated values as a tuple, parentheses are optional when creating a tuple.
c = True, 1, 3j, None#Creating a tuple with different data types
d = (5.6)#There is no comma after the value. So Python considers it a float, not a tuple.
e = (1+3j)#Single complex value without comma,complex, not tuple
f = (1)#integer not tuple there is no comma
g = (True)#bool
h = (3j)#complex
i = 1,#Single element tuple using comma
j = True,#Single Boolean element tuple
k = 3j,#Single complex element tuple
l = tuple() #empty tuple
#m = tuple(1,2,3,4,5)  #error tuple() accepts only one argument
n = tuple([2,3,4])
o = tuple({4,5,6})
p = tuple({1:'a', 2:'b', 3:'c'})
q = tuple(range(1,6))
r = tuple('rakesh')
print(a, type(a))  # (1, 2, 3, 4, 5) <class 'tuple'>
print(b, type(b))  # (1, 2, 3, 4) <class 'tuple'>
print(c, type(c))  # (True, 1, 3j, None) <class 'tuple'>
print(d, type(d))  # 5.6 <class 'float'>
print(e, type(e))  # (1+3j) <class 'complex'>
print(f, type(f))  # 1 <class 'int'>
print(g, type(g))  # True <class 'bool'>
print(h, type(h))  # 3j <class 'complex'>
print(i, type(i))  # (1,) <class 'tuple'>
print(j, type(j))  # (True,) <class 'tuple'>
print(k, type(k))  # (3j,) <class 'tuple'>
print(l, type(l))  # () <class 'tuple'>
#print(m) 
print(n, type(n))  # (2, 3, 4) <class 'tuple'>
print(o, type(o))  # (4, 5, 6) <class 'tuple'>
print(p, type(p))  # (1, 2, 3) <class 'tuple'>
print(q, type(q))  # (1, 2, 3, 4, 5) <class 'tuple'>
print(r, type(r))  # ('r', 'a', 'k', 'e', 's', 'h') <class 'tuple'>

#Set (the set itself can be mutable, but the elements stored inside the set must be hashable.)
a = {}#Creating an empty dictionary (not a set)
b = set() # Creating an empty set using set()
c = {1,2,3,4}# Creating a set with elements
d = {1,1,2,2,2,3,3,3,4,4,4,4}# Set automatically removes duplicate elements
#e = {[1,2,3], 4, True}  #error # A list is mutable, so it cannot be an element of a set
#f = {{1,2,3}, 4, True}   #error # A set is mutable, so it cannot be an element of another set
#g = {{1:'a', 2:'b'}, 4, True}  #error # A dictionary is mutable, so it cannot be an element of a set
h = {(1,2,3), 4, True} # A tuple is immutable, so it can be an element of a set
i = {'rakesh', 4, True}# Creating a set with different data types
#j = set(1,2,2,3,3,4,4,4)# TypeError: set expected at most 1 argument, got 8
k = set([1,2,2,3,3,3])# Duplicate elements are removed
l = set((4,4,5,5,6,6))# Converting a tuple into a set
m = set({1:'a', 1:'b', 1:'c'})# Converting a dictionary into a set # Only dictionary keys are converted into a set # Duplicate dictionary keys are overwritten
n = set('rraakkeesshh')
o = set(range(1,6))
print(a, type(a))  # {} <class 'dict'>
print(b, type(b))  # set() <class 'set'>
print(c)           # {1, 2, 3, 4}
print(d)           # {1, 2, 3, 4}
print(e)           # TypeError: unhashable type: 'list'
print(f)           # TypeError: unhashable type: 'set'
print(g)           # TypeError: unhashable type: 'dict'
print(h)           # {(1, 2, 3), 4, True} (order may vary)
print(i)           # {'rakesh', 4, True} (order may vary)
print(j)           # TypeError: set expected at most 1 argument, got 8
print(k)           # {1, 2, 3}
print(l)           # {4, 5, 6}
print(m)           # {1}
print(n)           # {'r', 'a', 'k', 'e', 's', 'h'} (order may vary)
print(o)           # {1, 2, 3, 4, 5}
#Dict 
a = {}
b = dict() # Creating an empty dictionary using dict()
c = {1,2,3,4,5}#(This is a set, not a dictionary)
d = {1:'a', 2:'b', 3:'c', 4:'d'}
#e = {[1,2,3]:'a', 2:'b'}# A list is unhashable, so it cannot be used as a dictionary key
#f = {{1,2,3}:'a', 2:'b'}# A set is unhashable, so it cannot be used as a dictionary key
g = {'rakesh':'a', 2:'b'}# Creating a dictionary with different key types
h = {(1,2,3):'a', 2:'b'}# A tuple containing hashable elements can be used as a dictionary key
i = {1:'a', 1:'b', 1:'c', 2:'x', 2:'y'}# Duplicate keys are not allowed,# # Duplicate keys are not allowed
#j = dict(1,2,3,4,5)# dict() does not accept separate individual values like this
#k = dict(1:'a', 2:'b')# Dictionary key-value pairs must be provided in a valid format
l = dict({1:'a', 2:'b'})# Converting a dictionary into another dictionary
m = dict([(1,2), [3,4], (5,6)])# Creating a dictionary using a list of key-value pairs
n = dict( ((1,2),[3,4])) # Creating a dictionary using nested tuples and lists
print(a, type(a))  # {} <class 'dict'>
print(b)           # {}
print(c)           # {1, 2, 3, 4, 5}
print(d)           # {1: 'a', 2: 'b', 3: 'c', 4: 'd'}
print(e)           # TypeError: unhashable type: 'list'
print(f)           # TypeError: unhashable type: 'set'
print(g)           # {'rakesh': 'a', 2: 'b'}
print(h)           # {(1, 2, 3): 'a', 2: 'b'}
print(i)           # {1: 'c', 2: 'y'}
print(j)           # TypeError: dict expected at most 1 argument, got 5
print(k)           # SyntaxError: invalid syntax
print(l)           # {1: 'a', 2: 'b'}
print(m)           # {1: 2, 3: 4, 5: 6}
print(n)           # {1: 2, 3: 4}

# String
# A string is a collection of characters.
# We can create strings using single quotes (' '), double quotes (" ") or triple quotes (''' ''' / """ """ ).
a = 'rakesh'       # Creating a string using single quotes
b = "rakesh"       # Creating a string using double quotes
c = '''r
a
k
esh'''             # Creating a multiline string using triple quotes
print(a)           # rakesh
print(type(a))     # <class 'str'>
print(b)           # rakesh
print(type(b))     # <class 'str'>
print(c)           # r
                   # a
                   # k
                   # esh
print(type(c))     # <class 'str'>

#Range
a = range(5)       # Generates numbers from 0 to 4 (5 is excluded)
b = range(3, 7)    # Generates numbers from 3 to 6 (7 is excluded)
c = range(3, 9, 2) # Generates numbers from 3 to 8, with a step of 2
d = range(9, 3, -1) # Generates numbers in reverse order from 9 to 4
print(a)           # range(0, 5) - Displays the range object
print(*a)          # 0 1 2 3 4 - * unpacks the range values
print(*b)          # 3 4 5 6
print(*c)          # 3 5 7
print(*d)          # 9 8 7 6 5 4

#Slicing is used to access a group of elements from a sequence (like a list, tuple, and string).
#variable[start : stop : step]
a = [4,1,2,3,5]
print(a[:])       # [4, 1, 2, 3, 5]
print(a[:3])      # [4, 1, 2]
print(a[2:])      # [2, 3, 5]
print(a[::-1])    # [5, 3, 2, 1, 4]
print(a[:3:-1])   # [5]
print(a[3::-1])   # [3, 2, 1, 4]
b = {3,2,4,6}
#print(b[:3])     # TypeError: Set does not support slicing
c = {1:'a', 2:'b', 3:'c'}
#print(c[:2])     # TypeError: Dictionary does not support slicing


#fronzenset
a = frozenset([1, 2, 3, 4])
print(a)        # frozenset({1, 2, 3, 4})
print(type(a))  # <class 'frozenset'>

#bytes:Bytes is an immutable sequence of integers that represents binary data (values from 0 to 255),bytes are used to store data in the form of binary values.
a = bytes([65, 66, 67, 68])#ascii 65 = A, 66 = B, 67 = C, 68 = D.
print(a)        # b'ABCD'
print(type(a))  # <class 'bytes'>
#Creating bytes using a string
a = bytes("hello", "utf-8")
print(a)        # b'hello'
print(type(a))  # <class 'bytes'>
#Bytes are immutable
a = bytes([10, 20, 30, 40])

# a[0] = 50  # TypeError: bytes object does not support item assignment

print(a)     
#bytearray:Bytearray is a mutable sequence of integers that represents binary data (values from 0 to 255).

a = bytearray([65, 66, 67, 68])
print(a)        # bytearray(b'ABCD')
print(type(a))  # <class 'bytearray'>
#Modifying bytearray (Mutable)
a = bytearray([65, 66, 67, 68])

a[0] = 70

print(a)  # bytearray(b'FBCD')