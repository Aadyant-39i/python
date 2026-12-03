import matplotlib.pyplot as plt

days   = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
scores = [20, 70, 83, 94, 71]

plt.plot(days, scores)
plt.title('My Quiz Score Tracker')
plt.xlabel('Day of the Week')
plt.ylabel('Score')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.plot(days, scores, color='green', marker='o', linestyle='dotted')
plt.show()

plt.bar(days, scores, color='darkred')
plt.title('My Quiz Score Bar Chart')
plt.xlabel('Day of the Week')
plt.ylabel('Score')
plt.ylim(0, 100)
plt.show()