import pandas as pd
df=pd.read_csv(r"C:\Users\MCA\Downloads\details.csv")
print("The data frame is:")
print(df)
df.to_excel("STUDENT info 2.xlsx",index=False)
