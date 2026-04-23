import pandas as pd

df = pd.read_csv("../data/history.csv")

print("=== Browser History Forensic Analysis ===\n")

print("Most Visited Domains:")
print(df['domain'].value_counts())

print("\nRecent Activity:")
print(df.sort_values(by='timestamp', ascending=False))

print("\nPotentially Suspicious Searches:")
suspicious = df[df['search'].str.contains('hack|recover|forensics', case=False)]
print(suspicious)