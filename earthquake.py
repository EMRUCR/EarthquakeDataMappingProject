import pandas as pd
import folium as flm

# creating dataframe
df = pd.read_excel("SampleData.xlsx")

# Combining Date and Time Columns
df["DateHour"] = pd.to_datetime(df["Tarih"].astype(str) + " " + df["Saat"], format= "%Y.%m.%d %H:%M:%S")

# Since we created a combined Date and Time column,
# we no longer need separate Date and Time columns. We can delete them.
df.drop(["Tarih","Saat"], axis=1 , inplace=True)

# If there is empty data in the ML column,
# we do the following to exclude it from the analysis:
df["ML"] = pd.to_numeric(df["ML"] , errors="coerce")

# We wanted ML not to include the empty rows in the analysis,
# but we can also delete the unnecessary data in the rows that are not 
# included in this analysis to avoid taking up space and increasing load.
df_clean = df.dropna(subset=["ML"])

# For mapping:
map_center = [38.0 , 35.0]
m = flm.Map(location = map_center, zoom_start = 5)

for idx , row in df_clean.iterrows():
    flm.CircleMarker(
    location =[row["Enlem(N)"], row["Boylam(E)"]],
    radius = row["ML"]*2,
    popup = f"Location = {row["Yer"]}<br>Magnitude:{row["ML"]}<br>Depth:{row["Derinlik(km)"]} KM",
    color = "crimson",
    fill = True,
    fill_color = "crimson"
    ).add_to(m)

m.save("Map_of_earthquakes.html")
print("Success!")