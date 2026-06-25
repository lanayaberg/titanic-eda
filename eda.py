import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/train.csv")

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df = df.drop("Cabin", axis=1)

print(df.isnull().sum())  # проверка, что пропуски ушли
sns.set_style('whitegrid')

# Выживаемость по полу
plt.figure(figsize=(6,4))
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title('Выживаемость по полу')
plt.savefig('images/survival_by_sex.png')
plt.close()

# Выживаемость по классу
plt.figure(figsize=(6,4))
sns.countplot(x='Pclass', hue='Survived', data=df)
plt.title('Выживаемость по классу каюты')
plt.savefig('images/survival_by_class.png')
plt.close()

# Распределение возраста
plt.figure(figsize=(6,4))
sns.histplot(df['Age'], bins=30, kde=True)
plt.title('Распределение возраста пассажиров')
plt.savefig('images/age_distribution.png')
plt.close()

# Корреляция признаков
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title('Корреляция признаков')
plt.savefig('images/correlation_heatmap.png')
plt.close()
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
df['Title'] = df['Name'].str.extract(r' ([A-Za-z]+)\.')

print(df['Title'].value_counts())
