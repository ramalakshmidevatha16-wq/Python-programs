import pandas as pd
data = {
    'Math': [90,80,70],
    'Science': [85,75,95]
}
df = pd.DataFrame(data)
df['Average']=df.mean(axis=1)
print(df)
