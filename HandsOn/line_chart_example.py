import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('student_performance.csv')
sample = df.head(10)
plt.figure()
plt.plot(sample['Roll'], sample['Average'], marker='o')
plt.title('Average Marks - First 10 Students')
plt.xlabel('Roll')
plt.ylabel('Average Marks')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_trend_first10.png')
print('Saved avg_trend_first10.png')