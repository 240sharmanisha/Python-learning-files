fruits={"apple","banana","mango","orange"}
print(fruits)
fruits.add("grape")
print(fruits) #basic set operations

fruits={"apple","banana","mango","orange"}
veg={"carrot","potato","tomato"}
union_set=fruits|veg
print(union_set) #union of sets

set1={1,1,2,3,4,5}
set2={4,5,6,7,8}
intersection_set=set1&set2
print(intersection_set) #interssection of sets

set1={1,1,2,3,4,5}
set2={4,5,6,7,8}
difference_set=set1-set2
print(difference_set) #difference of sets

fruits={"apple","banana","mango","orange"}
print(fruits)
fruits.add("grape")
fruits.add("cherry")
print(fruits)

set1={1,1,2,3,4,5}
set2={4,5,6,7,8}
set1.difference_update(set2)
print(set1) # differnce update

subset_set = {10, 20}
main_set = {10, 20, 30, 40}
a=subset_set.issubset(main_set)
print(a) #sub set

subset_set = {10, 20}
main_set = {10, 20, 30, 40}
a=main_set.issuperset(subset_set)
print(a) # superset

set1={1,1,2,3,4,5}
set2={4,5,6,7,8}
a=set1.symmetric_difference(set2)
print(a) #symmetric difference

fruits={"apple","banana","mango","orange"}
print(fruits)
fruits.remove("banana")
print(fruits) # remove item from set

set1={1,1,2,3,4,5}
set2={4,5,6,7,8}
set1.difference_update({4,5,6})
print(set1)