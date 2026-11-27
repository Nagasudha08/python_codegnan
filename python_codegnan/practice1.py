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
