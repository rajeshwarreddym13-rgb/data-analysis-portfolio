import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../data/weather.csv")

print(df.head())
print(df.describe())

plt.figure(figsize=(8,5))
df.hist()
plt.show()
