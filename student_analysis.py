
# Student Performance Analysis

# Student details and their subject marks
students = {
    "Anu": [85, 90, 78],
    "Ravi": [45, 55, 60],
    "Priya": [92, 88, 95],
    "Kiran": [30, 35, 40],
    "Sneha": [75, 80, 85]
}

# Function to calculate average marks
def calculate_average(marks):
    return sum(marks) / len(marks)


# Function to check pass or fail
def check_result(average):
    if average >= 40:
        return "Pass"
    else:
        return "Fail"


# Display individual student results
print("STUDENT PERFORMANCE REPORT")
print("--------------------------")

for name, marks in students.items():
    average = calculate_average(marks)
    result = check_result(average)

    print("\nStudent:", name)
    print("Marks:", marks)
    print("Average:", round(average, 2))
    print("Result:", result)


# Calculate class average
total_marks = 0
total_subjects = 0

for marks in students.values():
    total_marks += sum(marks)
    total_subjects += len(marks)

class_average = total_marks / total_subjects

print("\n--------------------------")
print("Class Average:", round(class_average, 2))


# Find the topper
topper = max(
    students,
    key=lambda name: calculate_average(students[name])
)

print("Class Topper:", topper)
print("Topper Average:", calculate_average(students[topper]))
