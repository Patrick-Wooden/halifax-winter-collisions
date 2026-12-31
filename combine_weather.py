import pandas as pd

for year in range(2018,2027):
    df = pd.read_csv(f"data/weather_{year}.csv")
    print(year, df.shape)