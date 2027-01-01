'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''   LIST '''
"""
## Array Vs Lists

- Fixed Vs Dynamic Size
- Convenience -> Hetrogeneous
- Speed of Execution
- Memory
"""
"""
## Characterstics of a List

- Ordered
- Changeble/Mutable
- Hetrogeneous
- Can have duplicates
- are dynamic
- can be nested
- items can be accessed 
- can contain any kind of objects in python
"""
"""
L = [1,2,3,1]
L1 = [3,2,1]

L == L1  #false 
"""
""""" Creating a List"""

# # Empty
# L = []
# print(L)
# # 1D -> Homo
# L = [1, 2, 3, 4]
# print(L)
# # 2D
# L = [1, 2, [1, 2]]
# print(L)
# # 3D
# L = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
# print(L)
# # Hetrogenous
# L = [ 1, 2, 3, [1, 2], 'hello', 5.4, 5+6j]
# print(L)
# # Using Type conversion
# print(list('hello'))

"""     Accessing Items from a List"""
"""Indexing = {ek hi element access hoga bass} """
#### 1) positive 
#L = [1, 2, 3, 4]
#print(L[0]) #1
#print(L[3]) #4

#### 2) negative
#print(L[-1])  #4
#print(L[-3])  #2

#### now what if we got 2D or 3D
# L= [1, 2, 3, [4, 5]]
# print(L[3]) #[4, 5]
# print(L[3][0]) #4
# print(L[-1][-1]) #5

# L = [[[1,2],[3,4]],[[5,6],[7,8]]]
# print(L[0][1][1]) #4


"""Slicing = {end mai ye (N - 1) chalta hai} 
## Rule
- Step positive (1, 2, 3) → Left to Right.
- Step negative (-1, -2, -3) → Right to Left and isme steps (-1) dena imp hai verna wo +1 default rehta hai 

 """ 
# L= [1, 2, 3, 4, 5, 6, 7]
# print(L[0:3]) #[1, 2, 3]

# print(L[0:4]) #[1, 2, 3, 4]
# print(L[-1:-3:-1])#[4, 3]
# print(L[0::2]) #[1, 3]
# print(L[-5:-2:2])

# print(L[::-1]) #reverse list
# print(L[::+1]) #list

"""Adding Items to a List"""
""" # append """ # Ek baar mai ek hi add hoa hai 
# L =[1, 2, 3, 4]
# L.append(True)
# print(L) #[1, 2, 3, 4, True]


# L =[1, 2, 3, 4]
# L.append(5, 6)
# print(L) #ERROR


# L =[1, 2, 3, 4]
# L.append(5)
# print(L) #[1, 2, 3, 4, 5]


# L = [1, 2, 3, 4, 5]
# L.append([6, 7 ,8])
# print(L) #[1, 2, 3, 4, 5, [6, 7, 8]]

# l = [1, 2, 3, 4]
# l.append("delhi")
# print(l)#[1, 2, 3, 4, 'delhi']

""" # extend """ #isme ek saath bhot sare elements le sakte hai 
# L = [1, 2, 3, 4, 5]
# L.extend([6, 7 ,8])
# print(L) #[1, 2, 3, 4, 5, 6, 7, 8]

# L = [1, 2, 3, 4, 5]
# L.extend("delhi")
# print(L) #[1, 2, 3, 4, 5, 'd', 'e', 'l', 'h', 'i']

# l = []
# l.extend("delhi")
# print(l) #['d', 'e', 'l', 'h', 'i']

""" # insert """ #(x, A) x = position , A = number u want to change 
# L = [1, 2, 3, 4, 5]
# L.insert(1, 10)
# print(L)

""" Editing items in a List """
# L = [1,2,3,4,5]

# ####### editing with indexing
# L[-1] = 500

# # editing with slicing
# L[1:4:1] = [200, 300, 400]
# print(L) #[1, 200, 300, 400, 500]

""" Deleting items from a List """

"""dell""" # can delete particular + whole list 
# L = [1,2,3,4,5]
# # ## indexing
# # del  L[-1]
# # print(L) #[1, 2, 3, 4]

# ## slicing 
# del L[1:4]
# print(L) #[1, 5]

"""# remove""" # value ko dekh kar delete karta hai  
# L = [1,2,3,4,5]
# L.remove(3)
# print(L) #[1, 2, 4, 5]

""" pop """ # particluar kisi bhi 1 element ko address ke through and default mai last value always 
# L = [1,2,3,4,5]
# L.pop(2)
# print(L) #[1, 2, 4, 5]

# L1 = [1,2,3,4,5]
# L1.pop()
# print(L1) #[1, 2, 3, 4]

""" clear """  # list ke elements khali kar deta hai ...empty bana deta hai 
# L = [1,2,3,4,5]
# L.clear()
# print(L) #[]


# L = [1,2,3,4,5]
# L.clear(2)
# print(L) #Error


"""Operations on Lists"""
"""
1. Arithmetic
2. Membership
3. Loop
"""
"""1. Arithmetic membership """
# L1 = [1,2,3,4]
# L2 = [5,6,7,8]
# L3 = [ 8, 9, [3, 4, 5]]

# print(L1 + L2) #[1, 2, 3, 4, 5, 6, 7, 8]
# print(L1 * 3)  #[1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]
# print(5 in L2 ) #True
# print(3 in L1)  #False
# print([3, 4, 5] in L3) #True

"""3. Loop """
# L1 = [1,2,3,4,5]
# L2 = [1,2,3,4,[5,6]]
# L3 = [[[1,2],[3,4]],[[5,6],[7,8]]]

# for i in L1:
#     print(i)
##output - 
# 1
# 2
# 3
# 4
# 5

# for i in L2:
#     print(L2)
##
# [1, 2, 3, 4, [5, 6]]
# [1, 2, 3, 4, [5, 6]]
# [1, 2, 3, 4, [5, 6]]
# [1, 2, 3, 4, [5, 6]]
# [1, 2, 3, 4, [5, 6]]

# for i in L3:
#     print(L3)
# ##
# [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
# [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]

"""# List Functions """
### len/min/max/sorted
# L = [ 1, 2, 3, 4, 5]

"""len"""
#print(len(L)) #5

""" min"""
#print(min(L)) #1

"""max"""
#print(max(L)) #5

"""sorted"""
#print(sorted(L)) #[1, 2, 3, 4, 5]

"""sorted reverse {temprory} """
#print(sorted(L, reverse = True)) #[5, 4, 3, 2, 1]

"""# count """ # ek value kitni baar aa rhi hai 
# L1 = [1, 2, 3, 1, 4, 1]
# print(L1.count(1)) #3

"""# index""" # value ka index deta hai 
# print(L1.index(1)) #0
# print(L1.index(2)) #1

""" # reverse { permanent }"""
# L1 = [1, 2, 3, 1, 4, 1]
# L1.reverse()
# print(L1) #[1, 4, 1, 3, 2, 1]


"""# sort = permanent  (vs sorted = )"""
# L = [2,1,5,7,0]
# print(L)         #[2, 1, 5, 7, 0]
# print(sorted(L)) #[0, 1, 2, 5, 7]
# print(L)         #[2, 1, 5, 7, 0]
# L.sort()
# print(L)         #[0, 1, 2, 5, 7]
# print(L)         #[0, 1, 2, 5, 7]

""" # copy -> shallow copy banti hai   """
# L = [2,1,5,7,0]
# print(L) #[2, 1, 5, 7, 0]
# print(id(L)) #2920281520448
# L1 = L.copy()
# print(L1) #[2, 1, 5, 7, 0]
# print(id(L1)) #2920283793280


"""
List Comprehension


List Comprehension provides a concise way of creating lists.

newlist = [expression for item in iterable if condition == True]

Advantages of List Comprehension

More time-efficient and space-efficient than loops.
Require fewer lines of code.
Transforms iterative statement into a formula.

"""

# new_list = [expression for item in iterable ]
"""normal"""
# number = []
# for i in range(1, 6):
#     number.append(i)
# print(number)
##[1, 2, 3, 4, 5]

"""'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''' list comprehension"""
# number = [i for i in range(1, 6)]
# print(number)
##[1, 2, 3, 4, 5]

"""
i            = kyaa add karna hai 
for          = Loop start
i            = har baar milne wala element
range(1, 6)  = kahan se value leni hai 
"""
#""""""""""""" create list of numbers 
# numbers = [ x for x in range(1, 11)]
# print(numbers) #[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
"""
for x       = har number ko ek - ek karke uthaoo 
starting x  = us number ko new list mai add karo 
"""
#"""""""""""" create list of squares
"""normal"""
# sq = []
# for i in range(1, 6):
#     sq.append(i*i)
# print(sq) #[1, 4, 9, 16, 25]

"""L_C"""
# sq = [i*i for i in range(1, 6)]
# print(sq) 

#"""""""""""" create a list of even numbers
# even = [ x for x in range(1, 11) if x%2 == 0]
# print(even)

#""""""""""" convert names into upper case
# names = ["Dipesh", "Aman", "rahul"]
# upper_names = [name.upper() for name in names]
# print(upper_names) #['DIPESH', 'AMAN', 'RAHUL']

#"""""""""""" get names having more then 4 letters 
# names  = [ "bhupesh", "rahul", "aman", "sonu"]
# result = [name for name in names if len(name)>4]
# print(result) #['bhupesh', 'rahul']

"""IF-ELSE""""""""" 
#""""""""""even number s ko even and odd ko odd likho 
# result = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 11)]
# print(result) #['Odd', 'Even', 'Odd', 'Even', 'Odd', 'Even', 'Odd', 'Even', 'Odd', 'Even']

"""difference without ELSE and IF-ELSE """
# filters the value     =   changes value 

# only even numbers     =   every number gets a label

# if comes at the end   =   IF-ELSE comes before FOR

""" normal For Loop vs List Comprehension """
""" normal """
# result = []
# for x in range(1, 6):
#     result.append(x * 2)

# print(result) #[2, 4, 6, 8, 10]

"""'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''List comprehension"""
# result = [x * 2 for x in range(1, 6)]
# print(result) #[2, 4, 6, 8, 10]

""" advance version """
#""""""""""""""""""""""" extract first letter
# names  = [ "bhupesh", "rahul", "aman", "sonu"]

# result = [ name[0] for name in names ]
# print(result) #['b', 'r', 'a', 's']

#"""""""""""""""""""""" convert celsius to fahrengeit

# celsius = [ 0, 10, 20, 30, 40]
# faherengeit = [(c * 9/5)+32 for c in celsius]
# print(faherengeit) #[32.0, 50.0, 68.0, 86.0, 104.0]

""" nested List comprehnsion """
# matrix = [[1, 2], [3, 4], [5, 6]]
# result = [ x for row in matrix for x in row]
# print(result) #[1, 2, 3, 4, 5, 6]

#for row in matrix = har inner list ko uthao 
#for x in matrix = us inner ke har element ko uthao 
#x = new list mai dalo 

""" campus x question (abhi tak chatgpt ke the )"""
# ########## Add 1 to 10 numbers to a list
# number = [ i for i in range(1, 11)]
# print(number) #[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ########## # scalar multiplication on a vector
# v = [2,3,4]
# s = -3

# result = [s*i for i in v ]
# print(result) #[-6, -9, -12]

# ########### # Add squares
# L = [1,2,3,4,5]
# result = [i*i for i in L]
# print(result) #[1, 4, 9, 16, 25]

############## # Print all numbers divisible by 5 in the range of 1 to 50
# result = [x for x in range(1, 51) if x % 5 == 0]
# print(result)

############# # find languages which start with letter p
# languages = ['java','python','php','c','javascript']

# result = [language for language in languages if language.startswith('p')]
# print(result) #['python', 'php']

