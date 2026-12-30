import pandas as pd
df_2019 = pd.read_csv('data/Divvy_Trips_2019_Q1 - Divvy_Trips_2019_Q1.csv')
print(df_2019.shape)
print(df_2019.head())
print(df_2019.columns.to_list())

df_2020 = pd.read_csv('data/Divvy_Trips_2020_Q1 - Divvy_Trips_2020_Q1.csv')
print(df_2020.shape)
print(df_2020.head())
print(df_2020.columns.to_list())
df_2019 = df_2019.rename(columns= {
    "trip_id" : "ride_id",
    "start_time" : "started_at",
    "end_time" : "ended_at",
    "from_station_id" : "start_station_id",
    "to_station_id" : "end_station_id",
    "from_station_name" : "start_station_name",
    "to_station_name" : "end_station_name",
    "usertype" : "member_casual"
})
print(df_2019.columns.to_list())
print(df_2019["member_casual"].unique())
print(df_2020["member_casual"].unique())
df_2019["member_casual"] = df_2019["member_casual"].replace({
    "Subscriber":"member",
    "Customer":"casual"})
print(df_2019["member_casual"].unique())
columns = [
    "ride_id",
    "started_at",
    "ended_at",
    "start_station_id",
    "end_station_id",
    "start_station_name",
    "end_station_name",
    "member_casual"
]
df = pd.concat([df_2019[columns], df_2020[columns]])
print(df.shape)
print(df.head())
df["started_at"] = pd.to_datetime(df["started_at"])
df["ended_at"] = pd.to_datetime(df["ended_at"])
df["ride_length_min"] = (df["ended_at"] - df["started_at"]).dt.total_seconds() / 60
print(df[["started_at","ended_at","ride_length_min"]].head())
df["day_of_week"] = df["started_at"].dt.day_name()
print(df[["started_at","day_of_week"]].head())
print(df["ride_length_min"].describe())
print((df["ride_length_min"]<0).sum())
df =df[df["ride_length_min"]>0]
print(df.shape)
print((df["ride_length_min"]<=0).sum())
result = df.groupby("member_casual")["ride_length_min"].agg(["count","mean","median"])
print(result)
day_result = df.groupby(["member_casual","day_of_week"]).size().unstack()
print(day_result)
causal_stations = df[df["member_casual"]==("casual")]["start_station_name"].value_counts().head()
print(causal_stations)
df = df[df["start_station_name"]!="HQ QR"]
df = df[df["end_station_name"]!="HQ QR"]
causal_stations = df[df["member_casual"]==("casual")]["start_station_name"].value_counts().head(10)
print(causal_stations)
member_station =df[df["member_casual"]==("member")]["start_station_name"].value_counts().head(10)
print(member_station)
import matplotlib.pyplot as plt
days = ["Monday","Tuesday","Wednesday","Thursday","Friday", "Saturday","Sunday"]
day_result = day_result[days]
day_result.T.plot(kind="bar")
plt.title("Ride by Day of Week")
plt.xlabel("Days")
plt.ylabel("Number of Rides")
plt.tight_layout()
plt.savefig("Rides_by_Day.png")
plt.show()
plt.figure()
result["median"].plot(kind="bar")
plt.title("Median Ride Length by Rider Type")
plt.xlabel("Rider Types")
plt.ylabel("Minutes")
plt.tight_layout()
plt.savefig("median_ride_length.png")
plt.show()