import pandas as pd
import numpy as np

data = {
    'id': range(1, 41),
    'marque': ['Toyota','BMW','Renault','Peugeot','Ford'] * 8,
    'modele': ['A','B','C','D','E'] * 8,
    'annee': [2010,2012,2015,2018,2020] * 8,
    'kilometrage': [120000,90000,80000,60000,30000]*8,
    'carburant': ['Diesel','Essence','Diesel','Essence','Hybride'] * 8,
    'puissance': [90,120,110,130,150]*8,
    'nb_portes': [4,5,4,5,4]*8,
    'prix': [70000,90000,85000,120000,150000]*8,
    'vendu': [1,0,1,1,0]*8
}

df = pd.DataFrame(data)

df.loc[2, 'prix'] = np.nan
df.loc[5, 'kilometrage'] = np.nan
df.loc[10, 'carburant'] = np.nan

print(df.head())

print("Dimensions :", df.shape)
print("Types :")
print(df.dtypes)
print("Vendu :")
print(df['vendu'].value_counts())
print("NaN avant :")
print(df.isnull().sum())
for col in ['kilometrage','puissance','prix','annee','nb_portes']:
    df[col] = df[col].fillna(df[col].mean())
    
df['carburant'] = df['carburant'].fillna(df['carburant'].mode()[0])
print("NaN après :")
print(df.isnull().sum())