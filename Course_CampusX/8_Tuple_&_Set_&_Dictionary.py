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


# empty
# t1 = ()
# #print(t1)


# # create a tuple with a single item
# t=("hello",)
# #print(t)
# # homo
# t2 = (1, 2, 3, 4)
# #print(t2)
# #print(type(t2)) #<class 'tuple'>
# # hetro
# t3 = ('hello', 1, 2, True, [1, 2, 3])
# #print(t3)
# # tuple
# t5 = (1,2,3,(4,5))
# #print(t5)
# # using type conversion
# t6 = tuple('hello')
# #print(t6)  #('h', 'e', 'l', 'l', 'o')   


"""
Accessing Items
"""
"""Indexing"""
# print(t3) #(1, 2, 3, 4)
# print(t3[0]) #1
# print(t3[-1]) #4

    
"""Slicing"""
# print(t5[-1][0]) #4



"""Editing """
# t3 = ('hello', 1, 2, True, [1, 2, 3])
# print(t3)
# t3[0] = 100
# print(t3)
# # immutable just like strings

"""Deleting items"""
# t3 = ('hello', 1, 2, True, [1, 2, 3])
# print(t3) #('hello', 1, 2, True, [1, 2, 3])
# del t3
# print(t3) # name 't3' is not defined                                    


# t5 = (1, 2, 3, 4)
# print(t5)
# del t5[-1] #tuple' object doesn't support item deletion
# print(t5)


""" Operations on Tuples """
""" + and * """
# t1 = (1,2,3,4)
# t2 = (5,6,7,8)

# print(t1 + t2) #(1, 2, 3, 4, 5, 6, 7, 8)
# print(t2*3) #(5, 6, 7, 8, 5, 6, 7, 8, 5, 6, 7, 8) 

"""# membership"""
#print(2 in t2) #False
"""# iteration"""
# for i in t1:
#     print(i)
#1
#2
#3
#4


""" Tuple Functions """
"""# len/sum/min/max/sorted"""
# t1 = (1,2,3,4)
# t2 = (5,6,7,8)
# print(len(t1)) #4 
# print(sum(t2)) #26
# print(max(t2)) #8
# print(min(t1)) #1
# print(sorted(t1)) # [1, 2, 3, 4]
# print(sorted(t1, reverse = True)) #[4, 3, 2, 1]

"""# count"""
t = (52, 5, 6, 21, 1, 8, 8, 9, 8, 3, 2, 5, 8, 8, 9)
# print(t.count(8)) # 5


"""indexing """
# print(t.index(6)) # 3 


"""
####  Difference between Lists and Tuples :--

                            |           List                                            |            Tuple   

1. Syntax                   |    []                                                     |      ()

2. Mutability               |    badlegi                                                |      nhi badlegi

3. Speed                    |    slower                                                 |      Faster (always immutable are faster)

4. Memory                   |    jayada leta hai                                        |      kam leta hai 

5. Built in functionality   |    list mai jayada hai                                    |      tuple mai kam hai

6. Error prone              |    list is more error prone means                         |      less hota hai error prone 
                                jayada dikkat aati hai debugging ke vaqt                |       

7. Usability                |    normal data store jisko change karne mai issue nhi     |      koi bhi change na karde (result)

"""

"""example why immutable are faster than mutable"""

# import time 

# L = list(range(100000000))
# T = tuple(range(100000000))

# start = time.time()
# for i in L:
#   i*5
# print('List time',time.time()-start)

# start = time.time()
# for i in T:
#   i*5
# print('Tuple time',time.time()-start)

"""output :
List time 9.853569507598877
Tuple time 8.347511053085327
 """


"""reason why Tuple take less space then List"""
# import sys

# L = list(range(1000))
# T = tuple(range(1000))

# print('List size',sys.getsizeof(L))
# print('Tuple size',sys.getsizeof(T))

####  List size 9120
####  Tuple size 8056



"""reason why tuple is less error prone than List"""
######   [ List ]
# a = [1,2,3]
# b = a
    
# a.append(4)
# print(a) #[1, 2, 3, 4]
# print(b) #[1, 2, 3, 4]
""""""
#####  (  Tuple  )
# a = (1,2,3)
# b = a

# a = a + (4,)
# print(a) #(1, 2, 3, 4)
# print(b) #(1, 2, 3)

""" ab idhar dekho same chij List mai bhi kari and Tuple mai bhi but Tuple mai change sief 1 mai hua but list mai dono badal gaye """



"""Special Syntax"""
"""tuple packing """







"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" set """













"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""" Dictionary """