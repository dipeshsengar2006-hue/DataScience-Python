import pandas as pd

# pd.Series([1, 2, '3', 3])
# # 0    1
# # 1    2
# # 2    3
# # 3    3
# # dtype: object

# a = pd.Series([1, 2, 3])
# print(a)
# 0    1
# 1    2
# 2    3
# dtype: int64



# print(a.shape)
# (3,)

# print(a.size)  
# 3

# print(a.dtype)
# dtype('int64')



import numpy as np 

# arr = np.arange(1, 51)

# s = pd.Series(arr)  
# print(s)
# 0      1
# 1      2
# 2      3
# 3      4
# 4      5
# 5      6
# 6      7
# 7      8
# 8      9
# 9     10
# 10    11
# 11    12
# 12    13
# 13    14
# 14    15
# 15    16
# 16    17
# 17    18
# 18    19
# 19    20
# 20    21
# 21    22
# 22    23
# 23    24
# 24    25
# 25    26
# 26    27
# 27    28
# 28    29
# 29    30
# 30    31
# 31    32
# 32    33
# 33    34
# 34    35
# 35    36
# 36    37
# 37    38
# 38    39
# 39    40
# 40    41
# 41    42
# 42    43
# 43    44
# 44    45
# 45    46
# 46    47
# 47    48
# 48    49
# 49    50
# dtype: int64





# print(s[30])
# np.int64(31)


# print(s[3:6])
# 3    4
# 4    5
# 5    6
# dtype: int64






# print(s[3:10:2])  # 3 se start hai and 10-1 tak jana and 2 steps 
# 3     4
# 5     6
# 7     8
# 9    10
# dtype: int64





# #data frames 
# pd.DataFrame()





# pd.DataFrame([[1, 2, 3], [4, 5, 6]])
# 	0	1	2
# 0	1	2	3
# 1	4	5	6




# df = pd.DataFrame([[1, 2, 3], [4, 5, 6]], columns= ['A', 'B', 'C'])
# print(df)
# 	A	B	C
# 0	1	2	3
# 1	4	5	6




# print(df['A'])
# 0    1
# 1    4
# Name: A, dtype: int64





# type(df['A']), type(df)
# (pandas.Series, pandas.DataFrame)



# df.shape
# (2, 3)




# #df.dtype   #error coz that type is for series 
# #if u want to see type 
# print(df['A'].dtype)
# ##dtype('int64')




# df.describe() #statistical data show karti hai 
# 	A	B	C
# count	2.00000	2.00000	2.00000
# mean	2.50000	3.50000	4.50000
# std	2.12132	2.12132	2.12132
# min	1.00000	2.00000	3.00000
# 25%	1.75000	2.75000	3.75000
# 50%	2.50000	3.50000	4.50000
# 75%	3.25000	4.25000	5.25000
# max	4.00000	5.00000	6.00000




# df.describe(include ='all') 
# A	B	C
# count	2.00000	2.00000	2.00000
# mean	2.50000	3.50000	4.50000
# std	2.12132	2.12132	2.12132
# min	1.00000	2.00000	3.00000
# 25%	1.75000	2.75000	3.75000
# 50%	2.50000	3.50000	4.50000
# 75%	3.25000	4.25000	5.25000
# max	4.00000	5.00000	6.00000






# df.info()
# <class 'pandas.DataFrame'>
# RangeIndex: 2 entries, 0 to 1
# Data columns (total 3 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   A       2 non-null      int64
#  1   B       2 non-null      int64
#  2   C       2 non-null      int64
# dtypes: int64(3)
# memory usage: 180.0 bytes



# df[['A','B']]







# df[['A','B']]
# A	B
# 0	1	2
# 1	4	5



# df['A'][0]
# np.int64(1)


# df.columns
# ##Index(['A', 'B', 'C'], dtype='str')
    

# df.index  #index ki range
# ##RangeIndex(start=0, stop=2, step=1)



# df.size #rows and columns 
# #6



# df.T #transpose 
# 	0	1
# A	1	4
# B	2	5
# C	3	6



# df['A']= 2
# print(df)
# 	A	B	C
# 0	2	2	3
# 1	2	5	6



# df = 4
# df
# type(df)
# ###int
