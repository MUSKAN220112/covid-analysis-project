import plotly.express as px
import pandas as pd

# Load dataset
df = pd.read_csv(
    "data/daily-new-confirmed-covid-19-deaths-per-million-people.csv"
)

# Latest data
latest = df[df['Day'] == df['Day'].max()]

# Create world map
fig = px.choropleth(
    latest,
    locations="Code",
    color="New deaths (per 1M)",
    hover_name="Entity",
    title="COVID Deaths Per Million - World Map"
)

# Save HTML file
fig.write_html("world_map.html")

print("World map saved successfully")