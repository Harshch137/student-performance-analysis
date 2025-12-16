# ===============================
# Student Performance Analysis
# ===============================

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("students.csv")
print("Dataset:")
print(df)

# -------------------------------
# Basic Analysis
# -------------------------------

# Calculate average marks per subject
average_marks = df.mean(numeric_only=True)
print("\nAverage Marks:")
print(average_marks)

# Calculate total marks and find top student
df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)
top_student = df.loc[df["Total"].idxmax()]

print("\nTop Performing Student:")
print(top_student)

# -------------------------------
# Visualization 1: Average Marks
# -------------------------------
average_marks.plot(kind="bar")
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("average_marks.png")
plt.show()

# -------------------------------
# Visualization 2: Student-wise Comparison
# -------------------------------
df_melted = df.melt(
    id_vars="Name",
    value_vars=["Maths", "Science", "English"],
    var_name="Subject",
    value_name="Marks"
)

plt.figure()
sns.barplot(data=df_melted, x="Name", y="Marks", hue="Subject")
plt.title("Student Performance Comparison")
plt.tight_layout()
plt.savefig("subject_comparison.png")
plt.show()

print("\nAnalysis completed successfully!")
