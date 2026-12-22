import pandas as pd
df=pd.read_csv("details.csv",usecols=["std name","BATCH"])
print("The data frame is:")
print(df)
