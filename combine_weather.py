import pandas as pd

years = []

for year in range(2018,2027):
    df = pd.read_csv(f"data/weather_{year}.csv")
    years.append(df)

weather = pd.concat(years, ignore_index=True)
print(weather.shape)
weather = weather[weather["Date/Time"] <= "2026-10-31"] 

weather.to_csv("data/weather_raw.csv", index=False)