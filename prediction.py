import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(
    "data/daily-new-confirmed-covid-19-deaths-per-million-people.csv"
)

# Convert date column
df['Day'] = pd.to_datetime(df['Day'])

# Filter India data
india = df[df['Entity'] == 'India']

# Plot graph
plt.figure(figsize=(12,5))

plt.plot(
    india['Day'],
    india['New deaths (per 1M)'],
    color='red'
)

plt.title("India COVID Deaths Per Million")

plt.xlabel("Date")

plt.ylabel("New Deaths Per 1M")

plt.tight_layout()

plt.savefig("india_covid_deaths.png")

plt.show()