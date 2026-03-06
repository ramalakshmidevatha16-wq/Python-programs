import pandas as pd
data = {
    'Name': ['Tom', 'Jerry'],
    'Age': [20, 22]
}
df = pd.DataFrame(data)
print(df)
df['Age']=df['Age'].fillna(df['Age'].mean())
print(df)

