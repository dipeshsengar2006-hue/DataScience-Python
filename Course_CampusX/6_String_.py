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

