# #encapsulation
# class student:
#     def __init__(self):
#         self.name="sudha"
#         self.age=20
#     def display(self):
#         print(self.name)
#         print(self.age)
# s1=student()
# s1.display()
#abstraction
# from abc import ABC,abstractmethod
# class animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class dog(animal):
#     def sound(self):
#         print('dog barks')
# obj=dog()
# obj.sound()
#polymorphism
# class student1:
#     def study(self):
#         print("sudha studies python")
# class student2:
#     def study(self):
#         print("priya studies java")
# s1=student1()
# s2=student2()
# s1.study()
# s2.study()
# #inheritance
# class father:
#     def show(self):
#         print("this is father")
# class son(father):
#     pass
# obj=son()
# obj.show()
#opening file using open()
# file=open("filename","mode")
# file=open("student.txt", "r")
# data=file.read()
# print(data)
# file.close()
# #opening file using with
# with open("filename", "mode") as file:
# with open("student.txt", "r") as file:
#     data=file.read()
#     print(data)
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