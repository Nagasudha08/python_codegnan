#identity tokens and statement
a = 45
b = 35
c = 20
print(a + b + c)#100

#keywords
import keyword #Python's built-in keyword module.
print(keyword.kwlist)#Displays all keywords of python
print(len(keyword.kwlist))#Counts the total number of Python keywords

#Identifiers()#Identifiers are names used to identify variables, functions, classes, etc.
num1 = 10 #valid it start with letter
n2m = 20 #Valid identifier,Numbers can be used after the first character.
n_m = 30#Valid identifier Underscores are allowed
_num4 = 40#Valid identifier. An identifier can start with an underscore.
# 3num = 30#Invalid because an identifier cannot start with a number
# n@m = 40 #Invalid because special characters like @ are not allowed
# for = 30#Invalid because for is a Python keyword.
a = 30 
A = 20
print(a)#30 Python is case-sensitive. a and A are two different identifiers.
print(A)#20
#variables 
name = 'rakesh'#Creates a variable named name and stores a string value.
age = 23#Creates a variable named age and stores an integer value.

#assignment 
a = 40 #Assigns the value 40 to variable a
b = 50

#multiple assignment
a, b, c = 10, 20, 30
print(a, b, c)#10 20 30
a = b = c = 10
print(a, b, c)#10 10 10

#reassignment(Reassignment means changing the existing value of a variable.)
z = 10#Initially, z stores 10.
z = 20 #The old value is replaced with 20.
z = 30#The old value is replaced with 30.
print(z)#Displays the latest value.#30

#deleting variable
a = [1,2,3]
b = a 
del a 
#print(a)
print(b)#[1,2,3]

#swapping variables
a = 10
b = 20 
a,b = b,a 
print(a, b)#20 10

#without third variable
#using + and - 
a = 10
b = 20
a = a + b 
b = a - b 
a = a - b 
print(a, b)

#using * and /
a = 10
b = 20
a = a * b 
b = a / b 
a = a / b
print(a, b)

#using ^. A^A = 0, A^0 = A. (A^B)^C  = A^(B^C) 
a = 10  #^ cannot be used for float
b = 20
a = a ^ b 
b = a ^ b  #(a^b) ^ b = a ^ b ^ b = a ^ 0 = a
a = a ^ b  # (a^b) ^ a = a ^ b ^ a = b
print(a, b)

#single line comment
'''multi
line
comment
'''