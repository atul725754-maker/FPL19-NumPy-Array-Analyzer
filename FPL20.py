import pandas as pd

n = int(input())
records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append({"Name": name, "Marks": int(marks), "Attendance": int(attendance)})

df = pd.DataFrame(records)

# 1. Filter eligible students
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# 2. Sort by marks (descending), then name (ascending) for ties
eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True])

# 3. Display results
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("Total Eligible:", len(eligible))