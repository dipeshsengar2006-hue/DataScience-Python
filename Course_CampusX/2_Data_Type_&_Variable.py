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