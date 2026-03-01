"""person={"name":"Alice","age":30}
print(person["name"])
"""

person={"name":"Nisha","age":25}
print(person["name"])
person["City"]="Asansol"
print(person)
person["age"]=26
print(person) #basic dictionary operations

fruits={"name":"Apple","color":"Red"}
print(fruits["color"])
del fruits["name"]
print(fruits)# dictionary operations

n=[1,2,3,4,5]
n1=["a","b","c","d","e"]
new_dict=dict(zip(n,n1))
print(new_dict) # dictionary from list

clr={"fruit":"Apple","taste":"Sweet"}
clr.clear()
print(clr) # clear dictionary

a={"name":"Nisha","age":25}
b={"city":"Asansol","state":"West Bengal"}
merge={**a,**b}
print(merge) # merge two dictionaries

sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict["class"]["student"]["name"])
print(sampleDict["class"]["student"]["marks"]["history"]) # modify nested dictionary access
sampleDict["class"]["student"]["name"]="Nisha"
print(sampleDict) 

employees_name = ['Nisha', 'Muskan']
defaults = {"designation": 'Developer', "salary": 8000}
merged_dict = dict.fromkeys(employees_name, defaults)
print(merged_dict) # Initialize dictionary with default values
