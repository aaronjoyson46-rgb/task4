import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_csv('student_performance.csv')
# 1) Bar chart: average marks by subject\n
subject_means = df[['Math','Science','English','Computer','Social']].mean()
plt.figure() 
subject_means.plot(kind='bar')
plt.title('Average Marks by Subject')
plt.xlabel('Subject')
plt.ylabel('Average Marks')
plt.tight_layout()
plt.savefig('avg_marks_by_subject.png')
print('Saved avg_marks_by_subject.png')
# 2) Line chart: performance trend - average marks for all students (ordered by roll)
df_sorted = df.sort_values('Roll')
plt.figure()
plt.plot(df_sorted['Roll'],df_sorted['Average'], marker='o')
plt.title('Average Marks - All Students (by Roll)')
plt.xlabel('Roll')
plt.ylabel('Average Marks')
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig('avg_trend_all_students.png')
print('Saved avg_trend_all_students.png')
# 3) Pie chart: grade distribution
grade_counts = df['Grade'].value_counts()
plt.figure()
grade_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Grade Distribution')
plt.ylabel('')
plt.tight_layout()
plt.savefig('grade_distribution.png')
print('Saved grade_distribution.png')
# 4) Insights and report
total_students = len(df)
avg_overall = round(df['Average'].mean(),2)
highest_avg = df.loc[df['Average'].idxmax()]
lowest_avg = df.loc[df['Average'].idxmin()]
grade_breakdown = df['Grade'].value_counts().to_dict()
report = f'''STUDENT PERFORMANCE REPORT
Total students: {total_students}
Overall average marks: {avg_overall}
Top student: Name: {highest_avg['Name']}
Roll: {highest_avg['Roll']}
Average: {highest_avg['Average']}
Lowest student: Name: {lowest_avg['Name']}
Roll: {lowest_avg['Roll']}
Average: {lowest_avg['Average']}
Grade breakdown: {grade_breakdown},'''

with open('visual_report.txt', 'w') as f: f.write(report)
print('Saved visual_report.txt')
print(report)
# 5) Save report to text file       
with open('visual_report.txt', 'w') as f:
    f.write(report)
print('Saved visual_report.txt')
print(report)