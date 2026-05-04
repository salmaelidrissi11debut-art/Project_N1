import pandas as pd
import numpy as np


data = {
    "nom": ["Ali", "Sara", "Karim"],
    "age": [20, 22, 19],
    "note_math": [14, 12, 17],
    "note_info": [16, 14, 18],
    "note_anglais": [12, 10, 14],
    "ville": ["Rabat", "Casablanca", "Rabat"]
}

df2 = pd.DataFrame(data)
print("NaN avant :")
print(df2.isnull().sum())


df2['note_math'] = df2['note_math'].fillna(df2['note_math'].mean())
df2['note_info'] = df2['note_info'].fillna(df2['note_info'].mean())
df2['note_anglais'] = df2['note_anglais'].fillna(df2['note_anglais'].mean())
df2['age'] = df2['age'].fillna(df2['age'].mean())

df2['ville'] = df2['ville'].fillna("Inconnu")


print("NaN après :")
print(df2.isnull().sum())