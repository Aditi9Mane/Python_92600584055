import matplotlib.pyplot as plt

drivers = ['Lando Norris', 'Oscar Piastri',
           'Charles Leclerc', 'Lewis Hamilton']

points = [25, 18, 15, 12]

plt.figure(figsize=(7, 5))
plt.plot(drivers, points, marker='o')
plt.title("F1 Driver Points - Line Chart")
plt.xlabel("Drivers")
plt.ylabel("Points")
plt.xticks(rotation=30)
plt.show()

plt.figure(figsize=(7, 5))
plt.bar(drivers, points)
plt.title("F1 Driver Points - Bar Chart")
plt.xlabel("Drivers")
plt.ylabel("Points")
plt.xticks(rotation=30)
plt.show()

lap_times = [92, 93, 94, 92, 95, 93, 94, 96, 92, 95]

plt.figure(figsize=(7, 5))
plt.hist(lap_times, bins=5, edgecolor='black')
plt.title("F1 Lap Time - Histogram")
plt.xlabel("Lap Time (seconds)")
plt.ylabel("Frequency")
plt.show()

teams = ['McLaren', 'Ferrari']
team_points = [43, 27]

plt.figure(figsize=(7, 5))
plt.pie(team_points, labels=teams,
        autopct='%1.1f%%', startangle=90)
plt.title("F1 Team Points - Pie Chart")
plt.show()
