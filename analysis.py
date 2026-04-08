import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("air_pollution_real_csv")

print("Dataset Loaded Successfully!\n")

# Convert Date column
data['Date'] = pd.to_datetime(data['Date'])

# Average AQI by city
city_aqi = data.groupby("City")["AQI"].mean()

# Most polluted city
print("Most Polluted City:", city_aqi.idxmax())

# AQI Trend for Delhi
delhi = data[data["City"] == "Delhi"]

plt.figure()
plt.plot(delhi["Date"], delhi["AQI"], marker='o')
plt.title("AQI Trend (Delhi)")
plt.xlabel("Date")
plt.ylabel("AQI")
plt.xticks(rotation=45)
plt.savefig("aqi_trend.png")
plt.close()

# Bar Graph - AQI
plt.figure()
city_aqi.plot(kind="bar")
plt.title("Average AQI by City")
plt.savefig("city_aqi.png")
plt.close()


pm25 = data.groupby("City")["PM2.5"].mean()

plt.figure()
pm25.plot(kind="bar")
plt.title("Average PM2.5 by City")
plt.savefig("pm25.png")
plt.close()

print("Graphs generated successfully!")