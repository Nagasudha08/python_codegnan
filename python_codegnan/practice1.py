# x=[[1,3],[2,6],[8,10],[15,18]]
# result=[]
# for i in x:
#     if len(result)==0:
#         result.append(i)
#     elif result[-1][1]>=i[0]:
#         result[-1][1]=max(result[-1][1], i[1])
n=int(input("enter a no: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("factorial= ",fact)
#fibonacci
n=int(input("enter a no: "))
a=0
b=1
for i in range(n):
    print(i,end=" ")
    a,b=b,a+b
#11. reverse a string
n=input("enter a string: ")
reverse=""
for i in range(len(n)-1,-1,-1):
    reverse=reverse+n[i]
print("reverse: ",reverse)
#12. count vowels in a string
n=input("enter a string: ")
count=0
for i in n:
    if i in "AEIOUaeiou":
        count+=1
print("vowel count: ",count)
# 14. check whether a number is prime number or not 
n=int(input("enter a no: "))
if n<2:
    print("not a prime")
else:
    for i in range(2,n):
        if n%i==0:
            print("not a prime")
            break
    else:
        print("it is a prime no")
#count digits
n=int(input("enter a no: "))
count=0
while n>0:
    n=n//10
    count+=1
print("no of digits: ",count)
#reverse a no
n = input("Enter a number: ")
reverse = ""
for i in range(len(n) - 1, -1, -1):
    reverse = reverse + n[i]
print("Reverse:", reverse)
#palindrome number 
n=input("enter a no: ")
reverse=n[::-1]
if n==reverse:
    print("palindrome no")
else:
    print("not a palindrome no")

n=input("enter a no: ")
original=n
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
if original==reverse:
    print("palindrome")
else:
    print("not a palindrome")
# n=input("enter a string: ")
# reverse=""
# for i in range(len(n)-1,-1,-1):
#     reverse=reverse+s[i]
# if n==reverse:
#     print("palindrome")
# else:
#     print("not a palindrome")
#armstrong number
# n=input("enter ano: ")
# sum=0
# for i in n:
#     sum=sum+int(i)**len(n)
# if sum==int(n):
#     print("armstrong no")
# else:
#     print("not a armstrong no")
n=input("enter a no: ")
original=n
count=len(str(n))
sum=0
for i in range(count):
    digit=n%10
    sum=sum+digit**count
    n=n//10
if sum==original:
    print("armstrong no")
else:
    print("not an armstrong no")



#conditional statements
## positive negative zero
# n=int(input("enter number:"))
# if n>0:
#     print(n,"positive")
# elif n<0:
#     print(n,"negative")
# else:
#     print(n,"zero")
# n=int(int(input("enter n:")))
# for i in range(-n,n+1):
#     if i>0:
#         print(i,"positive")
#     elif i<0:
#         print(i,"negative")
#     else:
#         print(i,"zero")
#even odd
# n=int(input("enter n:"))
# if n%2==0:
#     print(n,"even")
# else:
#     print(n,"odd")
# n=int(int(input()))
# for i in range(0,n+1):
#     if i % 2==0:
#         print(i,"even")
#     else:
#         print(i,"odd")
# n=int(input("enter n:"))
# if n%5==0:
#     print("true")
# else:
# #     print("false")
###largest
# n=list(map(int,input("enter values:").split()))
# large=n[0]
# for i in n:
#     if i>large:
#         large=i
# print(large)
###smallest
# n=list(map(int,input("enter values:").split()))
# small=n[0]
# for i in n:
#     if i<small:
#         small=i
# print(small)
###eligibility to vote
# n=int(input("enter age:"))
# if n>=18:
#     print(n,"eligible to vote")
# else:
#     print(n,"not eligible to vote")
###pass or fail 
# n=int(input("enter marks:"))
# if n<=100 and n>=90:
#     print(n,"grade A")
# elif n<90 and n>=80:
#     print(n,"grade B")
# elif n<80 and n>=70:
#     print(n,"grade c")
# elif n<70 and n>=60:
#     print(n,"grade d")
# else:
#     print(n,"Fail")
##leap year  or not 
# n=int(input("enter year:"))
# if n%4==0 and n%100!=0 or n%400==0:
#     print(n,"leap year")
# else:
#     print(n,"not leap year")  
# n=int(input("enter:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b
# k=input("enter string:")
# m=""
# for i in range(len(k)-1,-1,-1):
#     m+=k[i]
# print(m)
# k=input("enter:")
# vowels="aeiouAEIOU"
# count=0
# for i in k:
#     if i   in vowels:
#         count+=1
# print(count)
#n%10 gives last digit of n
#n//10 removes last digit of n and gives the output floor divison