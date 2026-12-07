import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# ១. ឧទាហរណ៍ Line Chart (ការលក់ប្រចាំត្រីមាស)
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
sales = [1200, 1850, 1600, 2400]

sns.set_theme(style="whitegrid")
plt.figure(figsize=(6, 4))
plt.plot(quarters, sales, marker='o')
plt.title('Quarterly Sales')
plt.xlabel('Quarter')
plt.ylabel('Sales ($)')
plt.grid(True)
plt.show()

# ២. ឧទាហរណ៍ Bar Chart (ប្រៀបធៀបចំនួនសិស្សតាមថ្នាក់)
classes = ['Class A', 'Class B', 'Class C', 'Class D']
students = [32, 28, 35, 30]

plt.figure(figsize=(6, 4))
plt.bar(classes, students)
plt.title('Students per Class')
plt.xlabel('Class')
plt.ylabel('Number of Students')
plt.show()

df = pd.DataFrame({
    'Subject': ['Math', 'Science', 'English', 'History'],
    'Average_Score': [82, 76, 88, 74]
})

sns.barplot(data=df, x='Subject', y='Average_Score')
plt.title('Average Score by Subject')
plt.show()