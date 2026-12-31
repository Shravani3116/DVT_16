import matplotlib.pyplot as plt
students = ['Amit', 'Rahul', 'Priya', 'Sneha', 'Rohan']
marks = [85, 70, 90, 75, 80]
plt.plot(students, marks, marker='o')
plt.title("Student Marks - Line Graph")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.grid(True)
plt.show()
