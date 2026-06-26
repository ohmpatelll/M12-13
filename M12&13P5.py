#Problem 5
#Create a list of student averages and print class averages for each grade.

def get_student_averages(students):
  averages = []

  for name, grades in students.items():
    total = 0
    for i in range(len(grades)):
      total = total + grades[i]

    average = total / len(grades)
    averages.append([name, average])

  return averages

def display_student_averages(averages):
  print("\nStudent Grade Averages")
  for i in range(len(averages)):
    print(f'{averages[i][0]:<15}{averages[i][1]:.2f}')

def display_class_grade_averages(students):
  grade1_total = 0
  grade2_total = 0
  grade3_total = 0
  count = 0

  for name, grades in students.items():
    grade1_total = grade1_total + grades[0]
    grade2_total = grade2_total + grades[1]
    grade3_total = grade3_total + grades[2]
    count = count + 1

  print("\nClass Average For Each Grade")
  print(f'{"Grade 1":<15}{grade1_total / count:.2f}')
  print(f'{"Grade 2":<15}{grade2_total / count:.2f}')
  print(f'{"Grade 3":<15}{grade3_total / count:.2f}')


student_grades = {
  "Smith": [88, 92, 85],
  "Johnson": [91, 89, 94],
  "Williams": [76, 80, 78],
  "Brown": [95, 93, 96],
  "Jones": [83, 81, 85],
  "Garcia": [90, 88, 92],
  "Miller": [87, 84, 89],
  "Davis": [79, 82, 80],
  "Rodriguez": [98, 96, 99],
  "Wilson": [85, 87, 86]
}

student_averages = get_student_averages(student_grades)

display_student_averages(student_averages)
display_class_grade_averages(student_grades)
