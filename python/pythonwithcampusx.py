'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''git commands '''
# git add *
# git commit -m "Explaint the commit here"t push

# git push

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Print functions """

# print("hello") # hello
 
# print(5) # 5
   
# print("Dipesh", "Tilak", "Vinay") # Dipesh Tilak Vinay

# print(True)  #True

# print("India", 5, True)  # Indis 5 True

# print("Dipesh", "Tilak", "Vinay", sep= "/") # Dipesh/Tilak/Vinay
# print("Dipesh", "Tilak", "Vinay", sep= "-") # Dipesh-Tilak-Vinay

# print("Hello")  
# print("World")
#     # Hello 
#     # World
# print("Hello", end=" ")
# print("Wolrd")
    # Hello world


""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Data Types (DT) """
"""
1. BASIC TYPES - integer, float, boolean, complex and string
2. CONTAINER TYPES - list, tuples, sets and dictionary
3. USER DEFINED TYPES - Class (we will see this in oops)
"""
## 1.BASIC TYPES
'''Integer'''
#print(4)
#print(1e309)

'''float'''
#print(1.5e204)

'''boolean'''
#print(True)
#print(False)

'''Complex'''
#print(4 + 5j)

'''String'''
#print('India')
#print("India")
#print("""India""")

## 2.CONTAINER TYPES
'''list'''
#print([1, 2, 3, 4, 5]) #[1, 2, 3, 4, 5]

'''tuple'''
#print((1, 2, 3, 4, 5)) #(1, 2, 3, 4, 5)

'''sets'''
#rint({1, 2, 3, 4, 5}) #{1, 2, 3, 4, 5}

'''Dictionary'''
#print({"Name": "Dipesh", "Age": 20, "Gender": "Male"}) #{'Name': 'Dipesh', 'Age': 20, 'Gender': 'Male'}


""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Variable """
# in C language we have to declare variable first 
# int  a = 5

#But in python we do direct
#name = 'Dipesh'
#print(name)   # Dipesh

""" Dynamic Typing """
# We dont have to specify what type of Variable is,, it alredy understand by it self (example - python, PHP)
# Jaise C, Java mai variable declare karna padhta hai
""" Static Typing """
# We have to specify what type of Variable is,,,,
# Jaise Python mai variable declare nhi karna padhta

""" Dynamic Binding """
# name = True 
# print(name)  # True 

# name = "wow"
# print(name) # wow

#so yaha 1 hi variable baar baar diff. data type mai change ho jata hai 

""" Static Binding"""
#isme 1 hi variable k aap baar baar alagalag data type nhi de sakte if 1 baar wo int ho gaya then o gaya and if usse thik karna hai toh starting mai jaa kar phele wala change karo 


'''special syntax  (to assin 3 variable at once)'''
#a=3;b=4;c=6
#print(a)
#print(b)
#print(c)


""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Keywords """
#### aise words jo language apne particular use ke liye le leti hai and fr wo words hum normally use nhi kart sakte to avoid confusions and all 
#['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif',
# 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 
#  'raise', 'return', 'try', 'while', 'with', 'yield']

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Identifiers """
## identifiers are name which is used to idetify variable, functions, Class, module and others 

'''Rules :-'''
#1. start with alphabet or _(underscroll)
#2. 0, _, digits ye beech mai easily use kar sakte hai even double undersroll too 
#3. keywords ko as a identifiers use nhi kar sakte 

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Input Functions """
# input()

# input("Apna naam bata")
# # Apna naam bata(Dipesh)

# a = int(input("Enter value of a: "))
# b = int(input("Enter value of b: "))
# result = a + b
# print(result)

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Literals """
##Literals are raw data given in variable 
##        Now types of Literals 
#         1. Numeric Literals
#         2. String Literals
#         3. Boolean Literals
#         4. special Literals

''''''''''''''' 1. Numeric Literals '''
# a = 0b1010 #Binary Literal
# b = 100 #Decimal Literal
# c = 0o310 #Octal Literal 
# d = 0x12c # Hexadecimal Literal

'''Float numbers'''
# float_1 = 10.5
# float_2 = 1.5e2
# float_3 = 1.5e-3

'''complex numbers'''
# x = 3.14j or 4 + 3.14j
# print(a, b, c, d)
# print(float_1, float_2, float_3)
# print(x, x.imag, x.real)
#10 100 200 300
#10.5 150.0 0.0015
#3.14j 3.14 0.0

''''''''''''''' 2. string Literals '''
# string = ' python '
# strings = " python "
# multi_strings = """ python """
# #unicode = u"\U001f600\U001f606"#ye emoji ke liye use hota hai 
# raw_str = r" raw \n string "
# print(string)
# print(strings)
# print(multi_strings)
# #print(unicode)
# print(raw_str)

''''''''''''''''''' 3. Boolean '''
# a = True + 4 
# b = False + 5
# print("a:", a)
# print("b:",b)

'''''''''''''''''''4. special litreal '''
# a = None
# print(a)

"""""""""""""""""""""""""""""""""""""""""""""""""""" Operators """
#operators
# 1. Airthmetic Op. 
# 2.Comparison op. 
# 3.Logical op.
# 4.Bitwise op.
# 5.Assignment op.
# 6.Identif op.
# 7.Membership

''''Airthmetic operation '''
# x = 5
# y = 2
# print(x + y) #  7
# print(x - y) #  3
# print(x * y) #  10
# print(x / y) #  2.5
# print(x % y) #  1
# print(x ** y)#  25
# print(x // y) # 2

''''Comparison op.'''
# print(x > y) #  T
# print(x < y) #  F
# print(x >= y) # T
# print(x <= y) # F
# print(x == y) # F
# print(x != y) # T

''''' Logical op.'''
# x = True
# y = False
# print(x or y) #  T
# print(x and y) # F
# print(not x) #   F
# print(not y) #   T    

''''' Bitwise op. '''
# x = 2
# y = 3

# print(x & y) # 2
# 010
# 110
# ---
# 010

# print(x | y) # 3
# print(x >> 2) # 0
# print(x << 3) #24
# print(~x) # -3  

''''' Assignment op.'''
# a=3

# a += 3
# print(a)

# a -= 3
# print(a)

# a *= 3
# print(a)

# a /= 3
# print(a)

# a &= 3
# print(a)

''''' identity op.'''
# a = 3
# b = 3
# print( a is b) # True

# a = "Hello"
# b = "Hello"
# print(a is b) # True

# a =[1, 2, 3, 4, 5]
# b =[1, 2, 3, 4, 5]
# print(a is  b) #False

# a = "Hello - world"
# b = "Hello - world"
# print(a is b) # True  

# x = "Delhi"
# print("D" in x) # True

# b =[1, 2, 3, 4, 5]
# print(2 in b) # True

""""""""""""""""""""""""""""""""""""""""""""""""""""" if- elif - else """
########correct email - dieshsengar@gmail.com
########correct password - 1234

# email  = input("Enter you email: ")
# if "@" in email:
#     password = input("Enter your password: ")
#     if  email == "dieshsengar@gmail.com" and password == '1234':
#         print("Welcome")
#     elif email == "dieshsengar@gmail.com" and password != '1234':
#         print("Password is not valid!")
#         password = input("Enter your password again : ")
#         if password == '1234':
#             print("finally its correct, Welcome")
#         else :
#             print("Still incorrect")
#     else:
#         print("tujh se nhi hoga lala ")
# else:
#     print("Eee tu jaa ree")

""""""""""""""""""""""""""""""""""""""""""""""""""""" indentation """
""""""""""""""""""""""""""""""""""""""""""""""""""""" While loop """
# n = int(input("Enter your number: "))
# i = 1
# while(i<n):
#     print( i*n)
#     i+=1

'''Guess game '''
# import random 
# random.randint(1, 100)
# jackpot = random.randint(1, 100)
# guess = int(input("guess the number "))
# count = 1
# while jackpot != guess:
#     if guess < jackpot:

#         print("guess higher ")
#     else:
#         print("guess lower ")
#     guess = int(input("guess the number "))
#     count += 1
# print("Sahi jawab")

"""""""""""""""""""""""""""""""""""""""""""""""""""""'''''''''''''''''''''''''''''''''''''''''''''' For loop """
##### range function 
# range(1 , 11) # range(1, 11)

# list(range(1, 11)) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# list(range(5)) # [1, 2, 3, 4, 5]

# list(range(10, 0, -1)) #[10, 9, 8, 7 , 6, 5, 4, 3, 2, 1]

# list(range(1, 10, 2)) #[1, 3, 5, 7, 9]

# for i in "Kolkta":
#     print(i)
# for i in {1, 2, 3, 4, 5}:
#     print(i)

"""""""""""""""""""""""""""""""""""""""""""""""""""""''''''''''''''''''''''''''''''''''''''''''' Nested loop """
'''
*
**
***
****
*****
'''
# rows = int(input("Enter you rows: "))

# for rows in range(1, rows + 1):
#     for stars in range(rows):
#         print("*", end=" ")
#     print()

"""""""""""""""""""""""""""""""""""""""""""""""""""'''''''''''''''''''''''''''''''''''' break, continue, pass """
'''break'''
# for i in range(1, 10):
#     if i == 5:
#         break
#     print(i)



''''''
### printing prime numbers
# lower = int(input("Enter lower range: "))
# upper = int(input("Enter lower range: "))
# for i in range(lower, upper + 1):
#     for j in range(2, i):
#         if i%j == 0 :
#             break
#     else:
#         print(i)




'''continue'''
# for i in range(1, 10):
#     if i == 5:
#         continue
#     print(i)

'''pass''' 
##### jab hame koi adhuri cheez kuch time ke lite [talna ho] 
# for i in range(1, 10):
#     pass

"""""""""""""""""""""""""""""""""""""""""""""""""""'''''''''''''''''''''''''''''''''' Build in function """
'''1. print'''
# print("Hello")

'''2. input '''
# input("Enter your nuame: ")

'''3. type '''
# a = True 
# type(a)

'''int,,etc'''
# int(4.5)#4
#float
#decimal

"""""""""""""""""""""""""""""""""""""""""""''''''''''''''''''''''''''''''''''''''''''''''''''''' string """
'''
Strings are sequence of Characters

In Python specifically, strings are a sequence of Unicode Characters

- Creating Strings
- Accessing Strings
- Adding Chars to Strings
- Editing Strings
- Deleting Strings
- Operations on Strings
- String Functions 

'''
""" Creating Stings"""
# s = 'hello' 
# s = "hello"
# # multiline strings
# s = '''hello'''
# s = """hello"""
# s = str('hello')
# print(s)

# # Negative Indexing
# s = 'hello world'
# print(s[-3]) #r


# # Slicing
# s = 'hello world'
# print(s[6:0:-2]) #wol cause [space bhi index cover karta hai]
# print(s[::-1]) #dlrow olleh


# s = 'hello world'
# print(s[-1:-6:-1]) #dlrow

# print(s[::-1]) #dleow olleh

# s = 'hello world'   ## jab bhi reverse karte hai toh phela number bada aata hai for ex: [-1 > -6]
# print(s[-1:-6:-1]) #dlrow

'''Editing and Deleting in Strings'''
# s = 'hello world'
# s[0] = 'H'
# ------------>> TypeError 
# #### Python strings are immutable = toh wo change nhi hogi 


# s = 'hello world'
# del s
# print(s) #NameError: name 's' is not defined coz s delte ho gaya print hone se phele hi 


# s = 'hello world'
# del s[-1:-5:2]
# print(s) #TypeError: 'str' object does not support item deletion
# ######### coz changes are not allowed 

'''
Operations on Strings
Arithmetic Operations
Relational Operations
Logical Operations
Loops on Strings
Membership Operations

# '''
# print('delhi' + ' ' + 'mumbai') ## delhi mumbai
# print('delhi'*5) #delhidelhidelhidelhidelhi

# print("*"*50) #**************************************************

# s= 'delhi' != 'delhi'
# print(s) #false


# d = 'mumbai' > 'pune'
# print(d) #false
# # lexiographically


# d = 'Pune' > 'pune'
# print(d) #false

# c = 'hello' and 'world'
# print(c) # world coz ye 'and' wala theory use kar raha hai like 1 or 2nd maii se ek toh 2nd hi sahi but but but 
# c = ' ' and 'world'
# print(c) # ' '  

# f = 'hello' and 'world'
# print(f) # hello coz ye 'or' wala theory use kar raha hai like 1 or 2nd maii se ek toh 1st hi sahi 

# c = not 'hello'
# print(c)  # False 

# z =    not ' '
# print(z)  # True 

# for i in 'hello':
#   print(i)
# h
# e
# l
# l
# o


# for i in 'delhi':
# print('pune')
# # pune     [coz delhi mai 5 lettors hai]  
# # pune
# # pune
# # pune
# # pune

# f = 'D' in 'delhi'
# print(f) # false 

'''
Common Functions
len
max
min
sorted
'''
# p = len('Hello world')
# print(p)   # 11

# p = max('hello world')
# print(p)   # w
 

# p = min('hello world')
# print(p)   # ' '

# p = sorted('hello world')
# print(p)   #['h''e''l'l']

# w = sorted('hello world',reverse=True)
# print(w)  #['w', 'r', 'o', 'o', 'l', 'l', 'l', 'h', 'e', 'd', ' ']



'''
Capitalize/Title/Upper/Lower/Swapcase

'''

# s = 'hello world'
# print(s.capitalize())
# #Hello world


# s = 'hello world'
# s.title()  #Hello World

# s = 'hello world'
# print(s.upper())
# #HELLO WORLD

# 'Hello Wolrd'.lower()
# #hello wolrd

# s = 'Hello World'
# print(s.swapcase())
# #hELLO wORLD
'''## Count/Find/Index'''
# #'my name is nitish'.count('i') #3

# #'my name is nitish'.find('is') #8

# 'my name is nitish'.find('x') #-1
# 'dipesh sengar'.find('i')

# 'my name is nitish'.index('x')# error
# #value error

""" ## endswith/startswith """

# 'my name is nitish'.endswith('sho') # False
# 'my name is nitish'.startswith('1my') # False

""" format """
# name = 'nitish'
# gender = 'male'
# 'Hi my name is {} and I am a {}'.format(name, gender) or # 'Hi my name is {1} and I am a {0}'.format(gender, name)


'''## isalnum/ isalpha/ isdigit/ isidentifier'''

# 'nitish1234%'.isalnum()#False [alpha & digit]

# 'nitish'.isalpha()#True       [alpha hone chahiye bass]

# '123abc'.isdigit()#False      [digit hone chahiye bass]

# 'first-name'.isidentifier()#False   [identifire shi hai ya nhi wo check karta hai  ]

''' Split/Join '''  

# 'hi my name is nitish'.split() 
# #['hi', 'my', 'name', 'is', 'nitish']


# " ".join(['hi', 'my', 'name', 'is', 'nitish'])
# #hi my name is nitish





'''Replace'''
# 'hi my name is nitisrgewrhgh'.replace('nitisrgewrhgh','campusx')
# #hi my name is campusx


''' Strip '''
# 'nitish                           '.strip()
######nitish



""" questions related to strings """
''' 
Q. Find the length of a given string without using the len() function 
'''

# s = input('enter the string:')
# count = 0
# for i in s:
#     count += 1
# print(count)


'''
Q. Extract username from a given email. 
   Eg if the email is nitish24singh@gmail.com 
   then the username should be nitish24singh 

'''

# s = input("Enter your email :")

# pos = s.index('@')
# print(s[0:pos])


'''
Q. Count the frequency of a particular character in a provided string. 
   Eg 'hello how are you' is the string, the frequency of h in this string is 2.
'''
# s = input("Enter your string : ")
# n = input("Enter your frequency string : ")
# count = 0 
# for i in s:
#     if i == n:
#         count += 1
# print(count)




# s = input("Enter your string : ")
# n = input("Enter your frequency string : ")
# print(n.count(s))



'''
Q. Write a program which can remove a particular character from a string.
'''
# s = input("Enter your string : ")
# n = input("Enter your character to remove : ")
# result = ' '
# for i in s:
#     if i != n:
#         result += i

# print(result)

'''
Q. Write a program that can check whether a given string is palindrome or not.
   abba
   malayalam
'''
# s = input("Enter your string : ")
# Flag = True
# for i in range(0, len(s)//2):
#     if s[i] != s[len(s) - i - 1]:
#         Flag = False 
#         print("number is not palindrome")
        
# print("number is palindrome")

'''
Q. Write a program to count the number of words in a string without split()
'''
# s = input("Enter your string : ")
# L = []
# temp = ''

# for i in s:

#     if i != ' ':
#         temp += i
#     else:
#         L.append(temp)
#         temp = ''

# L.append(temp)
# print(L)

'''
Q. Write a python program to convert a string to title case without using the title()
'''

# s = input("Enter your string : ")
# L = []
# for i in s.split():
#     L.append(i[0].upper() + i[1: ].lower())
# print(" ".join(L))

'''
# Write a program that can convert an integer to string.
'''
# number = int(input('enter the number'))

# digits = '0123456789'
# result = ''
# while number != 0:
#   result = digits[number % 10] + result   
      ## if we take 1234
      ## 1234 % 10  = 4
      ## result = 4 
#   number = number//10
      ## 1234 // 10 = 123

# print(result)
# print(type(result))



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


"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Tuple """
"""
Tuples
A tuple in Python is similar to a list. The difference between the two is that we cannot change 
the elements of a tuple once it is assigned whereas we can change the elements of a list.

In short, a tuple is an immutable list. A tuple can not be changed in any way once it is created.



##Characterstics

Ordered
Unchangeble
Allows duplicate
"""
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" set """
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Dictionary """
