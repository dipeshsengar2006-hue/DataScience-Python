import math
import statistics as st
# num = [1, 1.1, 1.1, 1.1, 1.2, 3, 1.15, 1.11, 1.5, 1.1, 1.12]
# print(st.mean(num))
# print(st.median(num))
# print(st.mode(num))
# print(st.multimode(num))

import scipy.stats as s

#print(s.mode(num)) #ModeResult(mode=np.float64(1.1), count=np.int64(4))



"""quertiles"""


import pandas as pd

df = pd.read_csv(r"C:\Users\dipes\OneDrive\Desktop\data_science\heights.csv")

#print(df)

Q1=df['height'].quantile(0.25)
Q3=df['height'].quantile(0.75)


IQR=Q3-Q1

print(IQR)#0.9249999999999998

Upper_fence=Q3+1.5*IQR
lower_fence=Q1-1.5*IQR

print(Upper_fence)#7.6625
print(lower_fence)#3.962500000000001



print(df[(df['height']<Upper_fence)&(df['height']>lower_fence)])  # without Outliers




print(df[(df['height']<Upper_fence)&(df['height']>lower_fence)])   # without Outliers




