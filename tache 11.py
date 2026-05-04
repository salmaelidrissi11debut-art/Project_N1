from sklearn.preprocessing import LabelEncoder
import pandas as pd


data = {
    "nom": ["Ali", "Sara", "Karim"],
    "age": [20, 22, 19],
    "note_math": [14, 12, 17],
    "note_info": [16, 14, 18],
    "note_anglais": [12, 10, 14],
    "ville": ["Rabat", "Casablanca", "Rabat"]
}


df2 = pd.DataFrame(data)

df2['moyenne'] = ((df2['note_math'] + df2['note_info'] + df2['note_anglais']) / 3).round(2)


df2['admis'] = df2['moyenne'] >= 10


le = LabelEncoder()
df2['admis_encode'] = le.fit_transform(df2['admis'])

print("Label Encoding :")
print(df2[['admis', 'admis_encode']])


df_encoded = pd.get_dummies(df2, columns=['ville'], prefix='ville', drop_first=False)

print("\nColonnes après One-Hot Encoding :")
print(df_encoded.columns.tolist())

print("\nRésultat :")
print(df_encoded[['nom', 'ville_Rabat', 'ville_Casablanca']])