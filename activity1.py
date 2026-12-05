import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

df=pd.read_csv('heart.csv')
df.head()
df.shape
df.columns
df.describe()
df.isnull().sum()
print(df.info())

df.hist(figsize=(10,10),layout=(4,4))

df.plot(kind='box',subplots=True,layout=(4,4),figsize=(10,10))
sns.barplot(x='target', y='age', data=df)
df['sex'].value_counts().plot(kind='bar')
df['target'].value_counts().plot(kind='bar')
df['thal'].value_counts().plot(kind='bar')
plt.figure(figsize=(10,10))
sns.heatmap(df.corr(),annot=True)

sns.countplot(x='target',hue='sex',data=df)

sns.countplot(x='target',hue='cp',data=df)

sns.countplot(x='target',hue='thal',data=df)

plt.show()