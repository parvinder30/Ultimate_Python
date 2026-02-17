# Working with Lists Data Structure in Python 

print("Hello Lists")
L = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
print(L[-1])

# Getting Pars of a list by Slicing 

print(L[2:5])
print(L[2:100]) # Gives no out of index error 
print(L[::])
Rev_L1 = L[::-1]
print(Rev_L1)
L3 = L      # This way it will create a reference to same list using L3 so the ID is Same 
print(id(L3))
print(id(L))
L3 = L[:]       # THis will create a copy of list L with a different reference value independent of L 
print(id(L3))
print(id())

# Changing Item in a list based on INDEX Value 
l = [12, 34, 45, 12, 13, 14, 46]
l[-1] = 1000
print(l)
# Changing the portion of a list using slicing 
l[2:5] = [100, 200, 300, 400]
print(l)
l[2:5] = [100]
print(l)    # The length of the string will expand or shink based on the values on the left side
# But this flexibility does not exist when we provide a step in slicing. 
l = [12, 34, 45, 12, 13, 14, 46]
l[2:4] = "abcdefghijkl"
l[2:10] = [] # we can delete a protion of list by assiging empty list using slicing
print(l)

l[:] = [1,2,4,5,6]
print(l)

l[3:3] = [10, 20, 30, 40]
print(l)

# Sorting a list based on key values  as a param 

animal=['cow', 'dog', 'bat' , 'crow', "Wolf", "Lion", "Bull"]
print(animal)
animal.sort()
print(animal)
animal.sort(reverse=True)
print(animal)
animal.sort(key=str.lower)
print(animal )
animal.sort(key=str.upper)
print(animal)
animal.sort(key=len)
print(animal)

# Reversing a List 

num = [1, 2, 3, 4, 6, 7, 8, 9, 0]
print(num)
# num.reverse()
# print(num)
# print(num)

# Use reversed if don't want to change existing list

num1 = list(reversed(num))
print(num1)
print(num)

# Finding an element in a list

numbers = [12,34,56,34,56,78,0,56,7686,454,564,34,464,56]

results = 100 not in numbers
print(results)

numbers.index(56,3,8)

# Is want to count the number of occurences of a value use count()\
    
numbers.count(56)

# Agumented Assignment vs Simple Assignement 
#lis *= lis2

num10 = [10,20,30]
id(num10)
num10 = num10 +[40,50,60]
print(num10)
id(num10)

num20 = [1, 2, 3, 4]
id(num20)

num20 += [5,6,7]
print(id(num20))
