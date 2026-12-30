import pandas as pd
df = pd.read_csv('data/collisions_raw.csv')
print(df.columns)
print(df["ROAD_SURFACE"].value_counts(dropna=False))

print(df["ROAD_SURFACE"].value_counts(dropna=False, normalize=True))