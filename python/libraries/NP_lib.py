'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''git commands '''
# git add *
# git commit -m "Explaint the commit here"t push

# git push
""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
#numpy = vector

# l = [1, 2, 3, 4, 5, 6]
# for i in range(len(l)):
#     print(l[i], end = " ")
#     if i % 2 != 0:
#         print("\n")

# 1 2 
# 3 4 
# 5 6 



#import numpy as np
# one_d = np.array([1, 2, 3]) #1D
# two_d = np.array([[4, 5, 6], [1, 2, 3]]) #2D
# a = np.array([[[1, 4], [2, 3]]]) #3D

# print(a)
# print(a.shape)
# print(a.size)
# print(a.dtype)
# print(a.ndim)

# # [[[1 4]
# #   [2 3]]]
# # (1, 2, 2)
# # 4
# # int64
# # 3

"""Broadcasting"""
#lentgh badhna matrix ki to do operation coz jab shape same hone tabhi perform hoga 2x2 = 2x2 hona chahiye means samne number 
import numpy as np
# a = np.array([[1, 2, 3], [4, 5, 6]])
# print("Array 1 shape", a.shape)
# b = np.array([[1],[1]]) # 2, 1

# print("Array 2 shape", b.shape)
# print(a + b)
#   Array 1 shape (2, 3)
#   Array 2 shape (2, 1)
#   [[2 3 4]
#    [5 6 7]]



# print(a[0,1])
# a[0, 1]=10

# c = a.copy()

# print("updated array", a)
# c[1, 0] = 5
# print("\n copied array", c,"\n", a)

"""bitwise operator """
# print(5<<3)

# print(5^7)
# print(np.bitwise_and(a, b))
"""diff deep copy and shallow copy """
#deep copy [inke internal address alag alag hote hai but not outer one [[1, 2]]]
#shallow copy mai [ inke internal address same hote hai not outer one [[1, 2]]]


""" array creation"""
a = np.array([1, 2, 3])
b = np.zeros((1, 2))
c = np.one((2, 3))
d = np.arrange((1, 10))
d = np.arrange((1, 10)).reshape(3, 3) # nor (4, 3)=12 3 extra

e = np.linespace(1, 10, 100)
f = np.eye(3)#M,N,K
print(a, "\n", f)