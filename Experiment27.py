# Experiment 27: Write a Python program for Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).

print("Student Exam Performance Prediction")

attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal assessment marks (out of 100): "))

if attendance >= 75 and marks >= 60:
    result = "High Performance"

elif attendance >= 60 and marks >= 40:
    result = "Average Performance"

else:
    result = "Low Performance"

print("\nStudent Performance:", result)

if attendance < 75:
    print("Warning: Attendance is below 75%.")

if marks < 40:
    print("Warning: Internal assessment marks are low.")