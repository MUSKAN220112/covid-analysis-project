import pandas as pd

df = pd.read_csv(
    r"C:\Users\GURU\Downloads\daily-new-confirmed-covid-19-deaths-per-million-people.filtered\daily-new-confirmed-covid-19-deaths-per-million-people.csv"
)

# Basic info
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
print(df.isnull().sum())

# Filter India data
india = df[df['Entity'] == 'India']

print(india.tail(10))