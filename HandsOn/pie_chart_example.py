import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('student_performance.csv')
grade_counts = df['Grade'].value_counts()
plt.figure()
grade_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Grade Distribution')
plt.ylabel('')
plt.tight_layout()
plt.savefig('grade_distribution.png')
print('Saved grade_distribution.png')