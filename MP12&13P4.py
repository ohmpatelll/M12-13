#Problem 4
#Create a dictionary with student name as the key and grade as the value.

def display_dictionary(students):
  total = 0

  print("\nStudent Grade Dictionary")
  print(f'{"Student":<15}{"Grade"}')
  print("-------------------")

  for name, grade in students.items():
    print(f'{name:<15}{grade}')
    total = total + grade

  average = total / len(students)
  print("-------------------")
  print(f'{"Class Average":<15}{average:.2f}')

student_grades = {
  "Smith": 88,
  "Johnson": 91,
  "Williams": 76,
  "Brown": 95,
  "Jones": 83,
  "Garcia": 90,
  "Miller": 87,
  "Davis": 79,
  "Rodriguez": 98,
  "Wilson": 85
}

display_dictionary(student_grades)
