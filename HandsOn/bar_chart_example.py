import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('student_performance.csv')
subject_means = df[['Math','Science','English','Computer','Social']].mean()
plt.figure()
subject_means.plot(kind='bar')
plt.title('Average Marks by Subject')
plt.xlabel('Subject')
plt.ylabel('Average Marks')
plt.tight_layout()
plt.savefig('avg_marks_by_subject.png')
print('Saved avg_marks_by_subject.png')