import numpy as np
import pandas as pd

#Example data: heart rate values
heart_rates = np.array([1,2,3,4,5,6,7,8,9])

#method 1: Numpy
Q1 = np.percentile(heart_rates, 25)
Q2 = np.percentile(heart_rates, 50)
Q3 = np.percentile(heart_rates, 75)
IQR = Q3-Q1

print(f"Q1 = {Q1:.1f}")
print(f"Q2(Median) = {Q2:.1f}")
print(f"Q1 = {Q3:.1f}")
print(f"IQR = {IQR:.1f}")

#method 2: pandas


s = pd.Series(heart_rates)
summary = s.describe(percentiles=[0.25, 0.5, 0.75])
print(summary)
