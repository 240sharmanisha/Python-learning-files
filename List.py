"""#x=[1,1,2,2.2,3,"Nisha",False]
#print(x[0])
#print(x[5])
#print(x[6])
a=[1,2,3,4,5]
print(a[0:4])
#square[x**2 for x in range(6)]
#print(square)
numbers=[10,7,5,3,1]
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)
"""
#basic list operations
list=[1,2.2,3,"Nisha",True]
print(list)
#Sum and Average of List
number=[1,2,3,4,5]
total=sum(number)
len=len(number)
average=total/len
print(average)

#minimum and maximum
number=[1,2,3,4,5]
print(min(number))
print(max(number))
number.reverse()
print(number)
number.sort()
print(number)
number=[1,2,3,4,5]
copy=number
print(copy)
square=[x**2 for x in range(6)]
print(square)
list=[1,2,3,4,5]
lists=[6,7,8,9,10]
combined=list+lists
print(combined)
a=[1,1,2,2,3,4,5,5,6,"Nisha"]
Occurrence=a.count(1)
print(Occurrence)