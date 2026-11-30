import pandas as pd
import numpy as np

data = {
    'Driver': ['Lando Norris', 'Oscar Piastri',
               'Charles Leclerc', 'Lewis Hamilton',
               'Carlos Sainz'],
    'Team': ['McLaren', 'McLaren', 'Ferrari',
             'Ferrari', 'Williams'],
    'Points': [25, np.nan, 18, 15, np.nan],
    'Fastest_Lap': [92.5, 93.1, np.nan, 94.2, 95.0]
}

df = pd.DataFrame(data)

print("Original F1 Data:")
print(df)

print("\nAfter dropna():")
print(df.dropna())

print("\nAfter fillna(0):")
print(df.fillna(0))

df['Points'] = df['Points'].fillna(df['Points'].mean())
df['Fastest_Lap'] = df['Fastest_Lap'].fillna(df['Fastest_Lap'].mean())

print("\nAfter filling missing Points with mean:")
print(df)