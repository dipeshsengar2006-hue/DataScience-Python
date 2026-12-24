'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''git commands '''
# git add *
# git commit -m "Explaint the commit here" 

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



import numpy as np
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

"""1. view() in NumPy
Creates a new array that shares the same underlying data.

Changes made to the view can affect the original array.

Does not create a separate copy of the data.



2. copy() in NumPy
Creates a new array with independent data.

Changes made to the copied array do not affect the original array.

Allocates separate memory for the data.

"""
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
# a = np.array([1, 2, 3])
# b = np.zeros((1, 2))
# c = np.one((2, 3))
# d = np.arrange((1, 10))
# d = np.arrange((1, 10)).reshape(3, 3) # nor (4, 3)=12 3 extra

# e = np.linespace(1, 10, 100)
# f = np.eye(3)#M,N,K
# print(np.full((2, 3), 5)) # fill array with 5
# print(np.empty((2, 3))) # remove garbage value (5e - 23333 example hai ye ek)
# print(a, "\n", f)


# a = np.eye(4, 5, 1)
# print(a)


# b = np.eye(4, 5, -1)
# print(b)



# a = np.arange(12).reshape(3, 4, order="F") #12 = range hai ,,, 3x4 matrix size
# print(a)

####[[ 0  3  6  9]
#### [ 1  4  7 10]
#####[ 2  5  8 11]]
# 0
"""
C = row major
F = Coloumn major

"""
# it = np.nditer(a) #nditer = matrix loop
# for x in it:
#     print(x)
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# 11


# a = np.arange(12).reshape(3, 4, order="C")
# b = np.arange(12).reshape(3, 4, order="F")
# print(a)
# print(b)

# result = np.add(a,b) # no. input 2 only and output 1 
# print(result)

# print(a.ravel()) # 1D array [view]
# print(a.flatten()) # 1D array [copy]
# print(a)


"""vactorization is the reason of numpy is a fast than python"""
"""method vs fuction"""
""" method = class ke andar banai jati hai and uskoaccess karne ke  (.)dot lagate hai  
    function = class ke bhar banaya jata hai """




""""
makin our own universal function
"""
# def addition(x: np.ndarray, y: np.ndarray) -> np.ndarray:
#     return x + y 

# func = np.frompyfunc(addition, 2, 1)  #"frompyfunc": Unknown word.
# print(func(a, b)) # 2 nout 1  """ nout: unknown word"""



# a = np.arange(2, 51, 2)
# print(a)#[ 2  4  6  8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50]

# b = np.array([1, 2, 3])
# print(b[True, False, True])

"""boolean array """
# a = np.arange(1, 51)
# print(a[(a<20) & (a == 1)])# 1


"""dimention = axis"""
# # axis  1 = rows
# # axis  0 = coloumns

# a = np.arange(1, 11).reshape(2, 5)
# print(a)
#   # [[ 1  2  3  4  5]
#   #  [ 6  7  8  9 10]]
# print(a.sum(axis=0)) # sum alng with the coloumn
# ###[ 7  9 11 13 15]
# print(a.sum(axis=1)) # sum alng with the rows
# ### [15 40]

# """strings in numpy"""
# st = np.array(['a', 'b'])
# print(st.dtype)


"""linear algebra"""
from numpy import linalg as la

a = np.arange(1, 11). reshape(2, 5)
print(a)


# b = a + 1
# b = b.T # transpose (array)
#np.matrix_transpose() #numpy ka transpose hai ye 
#print(b)

# a @ b #(array ki dot product)
# np.matmul(a, b) ##(numpy ki dot product)

""" array[row_start:row_end:row_step, column_start:column_end:column_step]"""
# a = a[:, 1:-1:2]
# inverse = la.inv(a)
# print(inverse)
### [[-0.9  0.4]
### [ 0.7 -0.2]]

# print("Rank of matric=x :\n",la.matrix_rank(a))
# ###Rank of matric=x :2

"""rank = 
0112  }
0012  } = rank = 3
0001  }
0000   no count in rank coz 0 


"""

####print(dir(la))   #list of all functions in linalg module
### ['LinAlgError', '__all__', '__builtins__', '__cached__', '__doc__',
# '__file__', '__loader__', '__name__', '__package__', '__path__', '__spec__', '_linalg', 
# '_umath_linalg', 'cholesky', 'cond', 'cross', 'det', 'diagonal', 'eig', 'eigh', 'eigvals', 'eigvalsh',
#  'inv', 'lstsq', 'matmul', 'matrix_norm', 'matrix_power', 'matrix_rank', 'matrix_transpose',
#  'multi_dot', 'norm', 'outer', 'pinv', 'qr', 'slogdet', 'solve', 'svd', 'svdvals', 'tensordot', 
# 'tensorinv', 'tensorsolve', 'test', 'trace', 'vecdot', 'vector_norm']


#1D =vector, 2D =scalar


"""day - 5"""
# import numpy as np 
# from numpy import linalg as la

# '''
# 2x +3y = 7
# 4x + 3y= 11
# '''
# a = np.array([[2, 3], [4, 3]])
# b = np.array([7, 11])
# print(la.solve(a, b)) # solve the linear equations
# # np.linalg.solve(a, b)

# # np.where "
# res = np.where(a>=2, np.where(a<4, "Y", "N"), "No")
# # print(res)


# # any all 
# np.random.seed(0)
# a = np.random.randint(1, 10, size= (10,))
# b = np.random.randint(1, 10, size= (10,))
# print(a, b)

# print(np.any(a%2==0))
# print(np.all(a%2==0))

# # stacking 
# old = np.stack((a, b), axis=0)
# c = np.vstack([a, b])
# print(f"Old:\n{old}\n\nNew:\n{c}")

# # print("Old\n %s\nNew\n%s" % (old, c))


# # spliting
# a = np.random.randint(1, 100, size= (50,)).reshape(10,5)
# # print(a.shape, a.ndim, a)
# for arr in np.array_split(a, 7): # split 
#     print(arr)
# # print(np.split(a, 10))


# print(np.array([4, 'nan']))



""""
view = address hota hai copy bhi 
copy = 
"""

"""
shallow  = external diff hoti hai internal same 
deep copy =  sab different hoti hai 
"""