students = [
    {"name": "Alice", "grades": [85, 92, 78, 95]},
    {"name": "Bob",   "grades": [76, 88, 65, 80]},
    {"name": "Charlie","grades": [90, 85, 88, 92]},
    {"name": "Diana", "grades": [70, 75, 82, 68]}
]

total_class_sum = 0
student_averages = []
highest_avg = 0
top_student = ""

print("=== Student Grade Report ===\n")

for student in students:
    name = student["name"]
    grades = student["grades"]
    
    total = 0
    highest = grades[0]
    lowest = grades[0]
    
    # Inner loop: calculate total, max, min
    for grade in grades:
        total += grade
        
        if grade > highest:
            highest = grade
        if grade < lowest:
            lowest = grade
    
    average = round(total / len(grades), 2)
    
    # Store for class statistics
    total_class_sum += total
    student_averages.append(average)
    
    if average > highest_avg:
        highest_avg = average
        top_student = name
    
    # Print student report
    print(f"Student: {name}")
    print(f"Grades : {grades}")
    print(f"Total  : {total}")
    print(f"Average: {average}")
    print(f"Highest: {highest} | Lowest: {lowest}")
    print("-" * 30)

# Class statistics
num_students = len(students)
class_average = round(total_class_sum / (num_students * 4), 2)   # 4 = number of grades per student

print(f"\n=== Class Summary ===")
print(f"Class Average     : {class_average}")
print(f"Top Performer     : {top_student} ({highest_avg})")
print(f"Total Students    : {num_students}")

# Count passed students
passed = 0
for avg in student_averages:
    if avg >= 75:
        passed += 1
print(f"Students Passed (>=75): {passed}/{num_students}")