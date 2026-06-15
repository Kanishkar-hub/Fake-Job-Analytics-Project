import pandas as pd

data = pd.read_csv("data/jobs.csv")

print("=== First 5 Rows ===")
print(data.head())

print("\n=== Dataset Shape ===")
print(data.shape)

print("\n=== Dataset Info ===")
data.info()

print("\n=== Job Title Counts ===")
print(data["job_title"].value_counts())

print("\n=== Real vs Fake Jobs ===")
print(data["status"].value_counts())

print(data.shape)
print(data["salary"].mean())

print(data["salary"].max())

print(data.loc[data["salary"].idxmax()])

print(data[data["status"] == "Fake"])

print(data["registration_fee"].sum())

print(data["registration_fee"].mean())

print(data[data["registration_fee"] > 0])

import matplotlib.pyplot as plt

status_counts = data["status"].value_counts()

status_counts.plot(kind="bar")

plt.title("Real vs Fake Jobs Analysis")
plt.xlabel("Job Status")
plt.ylabel("Number of Jobs")

plt.savefig("real_vs_fake_jobs.png")

total_jobs = len(data)
fake_jobs = len(data[data["status"] == "Fake"])

fake_percentage = (fake_jobs / total_jobs) * 100

print("Fake Job Percentage:", fake_percentage, "%")

plt.show()