#Create a dictionary where numbers (1–5) map to their squares.
my_result = {x:x*x for x in range(1,6)}
print(my_result)

#Create a dictionary of numbers (1–10) with only even numbers as keys and their cubes as values.
my_even = {x:x**3 for x in range(10) if x%2==0}
print(my_even)

#words = ["apple", "banana", "cherry"]
#string length map
words=["apple","banana","cherry"]
my_result={x:len(x) for x in words}
print(my_result)

#marks = {"A": 90, "B": 45, "C": 70, "D": 30}
#Create a new dictionary with only students scoring ≥ 50
marks = {"A": 90, "B": 45, "C": 70, "D": 30}

my_result={k:v for k,v in marks.items() if v>= 50}
print(my_result)

#d = {"a":1, "b":2, "c":3}
#Swap keys and values
d = {"a":1, "b":2, "c":3}
my_result={v:k for k,v in d.items()}
print(my_result)

#
d = {"a":1, "b":2, "c":1}
my_dict={}
for k,v in d.items():
    if v in my_dict:
        my_dict[v]=list(my_dict[v])
        my_dict[v].append(k)
    else:
        my_dict[v]=k
print(my_dict)

# result.setdefault(v, []).append(k)

#Convert all keys to uppercase:
#{"a":1, "b":2} → {"A":1, "B":2}
my_dict={"a":1,"b":2}
result={k.upper():v for k,v in my_dict.items()}
print(result)

#data = {"a":[1,2], "b":[2,3]}
#{1:"a", 2:"a,b", 3:"b"}
data = {"a":[1,2], "b":[2,3]}
my_dict={}
for k,v in data.items():
    for value in v:
        if value in my_dict:
            my_dict[value]=list(my_dict[value])
            my_dict[value].append(k)
        else:
            my_dict[value]=k
print(my_dict)

#merge 2 list and make dictionary
l1=[1,2,3,4,5,6,7,8,9,10]
l2=[11,12,13,14,15,16,17,18,19,20]
#my_dict=dict(zip(l1,l2))
#print(my_dict)
result={k:v for k,v in zip(l1,l2)}
print(result)


keys = ["a", "b", "c"]
values = [1, 2, 3]

my_dict = {}

for i in range(len(keys)):
    my_dict[keys[i]]=values[i]
print(my_dict)

#print(frequency_count(['apple', 'banana', 'apple', 'orange', 'banana', 'apple']))
def frequency_count(l1):
    my_dict={}
    for i in l1:
        if i in my_dict:
            my_dict[i]=my_dict[i]+1
        else:
            my_dict[i]=1
    return my_dict

print(frequency_count(['apple', 'banana', 'apple', 'orange', 'banana', 'apple']))

#merge 2 dictionary
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
#d1 = {**d1,**d2}
#d1 =d1 | d2
#d1.update(d2)
print(d1)

#remove key from dictionary
my_dict = {'a': 1, 'b': 2, 'c': 3}
my_dict.pop('b')
print(my_dict)


#most_frequent(['a', 'b', 'a', 'c', 'b', 'a'])
l1=['a', 'b', 'a', 'c', 'b', 'a']
my_dict={}
max=0
for i in l1:
    if i in my_dict:
        my_dict[i] += 1
    else:
        my_dict[i] = 1
for k,v in my_dict.items():
    if v> max:
        max=v
        result=k
    else:
        continue
print(result)


my_dict = {'a': 10, 'b': 20, 'c': 30}
result=0
for k,v in my_dict.items():
    result=result+v
print(result)

def count_freq(str1):
    my_dict={}
    for i in str1:
        my_dict[i]=my_dict.get(i,0)+1
    return my_dict

print(count_freq("dbbdjbdsjbdsbdfdf"))



#Merge Two Dictionaries
#Write a Python program to merge two dictionaries into one.
a={"a":1,"b":2}
b={"c":3,"d":4}
#a.update(b)
#a={**a,**b}
#a=a|b
for i in b:
    a[i]=b[i]
print(a)

#Sum of Dictionary Values
#Given a dictionary with numeric values, find the sum of all values.
my_dic={"a":10,"b":20,"c":30,"d":40}
result=0
for k,v in my_dic.items():
    result=result+v
print(result)


#Check Key Existence
#Write a program to check if a given key exists in a dictionary.
my_dict={"a":1,"b":2}
if "b" in my_dict:
    print("key exist")
else:
    print("key not exist")
#print(my_dict.get("c",0))



#Find Maximum and Minimum Value
#From a dictionary of numbers, find the key with the maximum value and the key with the minimum value.
my_di={"a":40,"b":30,"c":20,"d":25}
#max=0
#min=99
#for k,v in my_dict.items():
#    if v>max:
#        max=v
        #max_key_value=k
#    if v<min:
#        min=v
        #min_key_value=k
min_key_value=min(my_di,key=my_di.get)
#max_key_value= max(my_di,key=my_di.get)
#print(f"max key:{max_key_value} , min key:{min_key_value}")





#Sort Dictionary by Value
#Sort a dictionary by its values in ascending and descending order.
my_dict={"a":40,"b":43,"c":32,"d":24}
result=dict(sorted(my_dict.items(),key=lambda x:x[1],reverse=True))
print(result)

d=[
    {"name":"binit","age":25,"city":"bangaore"},
    {"name":"kumar","age":15,"city":"chennai"},
     {"name":"jo","age":35,"city":"mumbai"}
]

my_result= sorted(d,key=lambda x:x["age"])
print(my_result)



#Remove a Key from Dictionary
#Write a program to remove a specific key from a dictionary safely.
my_dict={"a":1,"b":2}
d={"f":5}
my_dict.pop("a")
my_dict["c"]=5
my_dict.update({"d":7})
my_dict=my_dict|d
print(my_dict)

#Count Frequency of Elements in a List
#Convert a list into a dictionary where keys are list elements and values are their frequencies.
l1=[1,2,3,4,1,2,3,4,1,1,2,3,4]
my_dict={}
for i in l1:
    my_dict[i]=my_dict.get(i,0)+1
print(my_dict)

#Nested Dictionary Access
#Given a nested dictionary, access a specific value using keys.

#Invert a Dictionary
#Swap keys and values in a dictionary (assume values are unique).

#Combine Dictionaries Adding Values for Common Keys
#Given two dictionaries with integer values, combine them so that common keys have their values summed.
