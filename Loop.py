#Print first 10 natural numbers using while loop

# i=1
# while i<=10:
#     print(i)
#     i+=1
    
# #Print first 10 natural numbers using for loop
# for i in range(1,11):
#     print(i)

# # Calculate sum of all numbers from 1 to a given number
# n = int(input("Enter a number n"))
# i = 1
# sum = 0
# while i <= n:
#     sum = sum+i
#     i += 1
#     print(sum, end=" ")

#Print multiplication table of a given number
# n=int(input("Enter a number "))
# for i in range(1,11):
#     mul=n*i
#     print(mul)


#Display numbers from a list using a loop

# list=[1,1,2,3,4,5,6,7]
# for i in list:
#     print(i,end=" ")

#Count the total number of digits in a number

# n=int(input("Enter a number"))
# count=0
# while n!=0:
#     count=count+1
#     n=n//10
# print("Digit",count)

#Print list in reverse order using a loop
# list=[10,20,30,40,50,60]
# list.reverse()
# for i in list:
#     print(i,end=" ")

#Display numbers from -10 to -1 using for loop
# for i in range(-10,0):
#     print(i,end=" ")

#Display a message “Done” after the successful execution of the for loop
# for i in range(0,6):
#     i+=1
#     print(i)
# print("Done")
# # Display Fibonacci series up to 10 terms
a=0
b=1
c=0
for i in range(10):
    print(c,end=" ")
    a=b
    b=c
    c=a+b

# Find the factorial of a given number
n=int(input("Enter a number"))
fact=1
i=1
while i<=n:
    fact=fact*i
    i+=1
    print(fact,end=" ")

# Reverse a integer number

n=int(input("Enter a number"))
rev=(int(str(n)[::-1]))
print(rev)
 
#  Print elements from a given list present at odd index positions
l=[1,2,3,4,5,6,7,8,9]
for i in range(len(l)):
    if i%2!=0:
        print(l[i],end=" ")

#  Calculate the cube of all numbers from 1 to a given number
n=int(input("Enter a number"))
sum=0
for i in range(1,n+1):
    cube=i**3
    sum=sum+cube
print(sum,end=" ")

#  Find the sum of a series of a number up to n terms
n=int(input("Enter a number"))
sum=0
i=1
while i<=n:
   sum=sum+i
   i+=1
print(sum,end=" ")