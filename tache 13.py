import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder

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

df = pd.get_dummies(df, columns=['carburant'])

le = LabelEncoder()
df['marque_encode'] = le.fit_transform(df['marque'])
df = df.drop(columns=['marque','modele'])

X = df.drop(columns=['vendu','id'])
y = df['vendu']


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Train :", X_train.shape)
print("Test :", X_test.shape)

scaler = StandardScaler()

X_train_sc = scaler.fit_transform(X_train)
X_test_sc = scaler.transform(X_test)

print("Moyenne :", np.mean(X_train_sc, axis=0))
print("Écart-type :", np.std(X_train_sc, axis=0))