
import matplotlib.pyplot as plt

# Student data
students = ['Amit', 'Rahul', 'Priya', 'Sneha', 'Rohan']
marks = [85, 70, 90, 75, 80]

# 1. Bar Chart
plt.figure(figsize=(6, 4))
plt.bar(students, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# 2. Line Graph
plt.figure(figsize=(6, 4))
plt.plot(students, marks, marker='o')
plt.title("Student Marks - Line Graph")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# 3. Pie Chart
plt.figure(figsize=(6, 4))
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Student Marks - Pie Chart")
plt.show()
