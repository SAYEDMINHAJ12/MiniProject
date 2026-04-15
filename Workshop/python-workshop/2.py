import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# -------------------------------
# FILE PATHS (AUTO DETECT)
# -------------------------------
excel_path = r"C:\Users\048\Documents\data.xlsx"
csv_path = r"C:\Users\048\Desktop\Minhaj\sample data.csv"

# -------------------------------
# LOAD DATA
# -------------------------------
if os.path.exists(excel_path):
    print("📊 Using Excel file")
    df = pd.read_excel(excel_path)

elif os.path.exists(csv_path):
    print("📊 Using CSV file")
    df = pd.read_csv(csv_path)

else:
    print("❌ No file found!")
    exit()

print("\n📋 Original Data:\n", df)

# -------------------------------
# DATA PROCESSING
# -------------------------------

# Extract marks (excluding Name column)
marks = df.iloc[:, 1:].values

# Calculate Average
df["Average"] = np.mean(marks, axis=1)

# Calculate Total
df["Total"] = np.sum(marks, axis=1)

# Assign Grades
def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"

df["Grade"] = df["Average"].apply(get_grade)

# -------------------------------
# TOPPER
# -------------------------------
topper = df.loc[df["Average"].idxmax()]

print("\n🏆 Topper:")
print(topper)

print("\n📊 Processed Data:\n", df)

# -------------------------------
# SAVE OUTPUT
# -------------------------------
output_path = r"C:\Users\048\Documents\student_report.xlsx"
df.to_excel(output_path, index=False)

# -------------------------------
# GRAPH 1: Average Marks
# -------------------------------
plt.figure()
plt.bar(df["Name"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Students")
plt.ylabel("Average")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"C:\Users\048\Documents\average_marks.png")
plt.show()

# -------------------------------
# GRAPH 2: Subject-wise Performance
# -------------------------------
subjects = df.columns[1:-3]

plt.figure()
for subject in subjects:
    plt.plot(df["Name"], df[subject], marker='o', label=subject)

plt.title("Subject-wise Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig(r"C:\Users\048\Documents\subject_performance.png")
plt.show()

# -------------------------------
# GRAPH 3: Grade Distribution
# -------------------------------
plt.figure()
df["Grade"].value_counts().plot(kind='bar')
plt.title("Grade Distribution")
plt.xlabel("Grades")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(r"C:\Users\048\Documents\grade_distribution.png")
plt.show()

print("\n✅ Student Performance Analysis Completed!")
print("📁 Check your Documents folder for results.")