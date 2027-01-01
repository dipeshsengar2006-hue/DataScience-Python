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
