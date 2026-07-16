import os


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("outputs", exist_ok=True)

plt.style.use("ggplot")

df = pd.read_csv("StudentPerformanceFactors.csv")

# 1. Gender Distribution
plt.figure(figsize=(6,5))
sns.countplot(data=df, x="Gender")
plt.title("Gender Distribution")
plt.savefig("outputs/gender_distribution.png")
plt.show()

# 2. Exam Score Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["Exam_Score"], bins=20)
plt.title("Exam Score Distribution")
plt.savefig("outputs/exam_score_histogram.png")
plt.show()

# 3. Attendance Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["Attendance"], bins=20)
plt.title("Attendance Distribution")
plt.savefig("outputs/attendance_distribution.png")
plt.show()

# 4. Hours Studied Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["Hours_Studied"], bins=20)
plt.title("Hours Studied Distribution")
plt.savefig("outputs/study_hours_distribution.png")
plt.show()

# 5. Correlation Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("outputs/correlation_heatmap.png")
plt.show()

# 6. Previous Scores vs Exam Score
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Previous_Scores", y="Exam_Score")
plt.title("Previous Scores vs Exam Score")
plt.savefig("outputs/previous_vs_examscore.png")
plt.show()

# 7. Motivation Level vs Exam Score
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="Motivation_Level", y="Exam_Score")
plt.title("Motivation Level vs Exam Score")
plt.savefig("outputs/motivation_examscore.png")
plt.show()

# 8. Family Income vs Exam Score
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="Family_Income", y="Exam_Score")
plt.title("Family Income vs Exam Score")
plt.savefig("outputs/family_income_examscore.png")
plt.show()

# 9. School Type vs Exam Score
plt.figure(figsize=(6,5))
sns.boxplot(data=df, x="School_Type", y="Exam_Score")
plt.title("School Type vs Exam Score")
plt.savefig("outputs/schooltype_examscore.png")
plt.show()

# 10. Exam Score Boxplot
plt.figure(figsize=(6,5))
sns.boxplot(y=df["Exam_Score"])
plt.title("Exam Score Boxplot")
plt.savefig("outputs/boxplot_examscore.png")
plt.show()
