import pandas as pd

print("---Part 1 - Pandas Series---")
scores = [98500, 87200, 76400, 65100, 54800]
players = pd.Series(scores, index=['Night Monkey', 'Silver Surfer', 'Thor of Asgard', 'Doctor Strange', 'Iron Man'])
print(players)

print()
print('---Part 2 - Pandas DataFrame---')
data = {
    'Player': ['Night Monkey', 'Silver Surfer', 'Thor of Asgard', 'Doctor Strange', 'Iron Man'],
    'Level': [42, 38, 35, 30, 27],
    'Score': [98500, 87200, 76400, 65100, 54800],
    'Wins': [210, 185, 162, 140, 118]
}
df = pd.DataFrame(data)
print(df)

print()
print('---Part 3 - Accesing Rows---')
print("row 0: ", df.loc[0])
print()
print("Row 2 to 3: ", df.loc[2:3])

print()
print('---Part 4: Reading CSV Files---')
full_df = pd.read_csv('leaderboard.csv')
print("first 5 rows (head): ")
print(full_df.head())
print("\nLast 3 rows (tail): ")
print(full_df.tail(3))
print("\nDataset Info: ")
print(full_df.info())

print()
print('---Part 5: Cleaning Data---')
print("Dropping rows with missing values: ")
clean_df = full_df.dropna()
print(clean_df.to_string())
print("\nMissing values in each column: ")
filled_df = full_df.fillna(0)
print(filled_df.to_string())
