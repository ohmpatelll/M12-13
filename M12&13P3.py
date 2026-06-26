#Problem 3
#Load last names and scores from a file.
#Find and display the highest and lowest scores.

def load_data(file_name):
  names = []
  scores = []

  with open(file_name, "r") as student_file:
    for line in student_file:
      student_data = line.strip().split(",")
      names.append(student_data[0].strip())
      scores.append(int(student_data[1]))

  return names, scores

def display_students(names, scores):
  print("\nStudent Scores From File")
  for i in range(len(names)):
    print(f'{names[i]:<15}{scores[i]}')

def display_highest(names, scores):
  high_var = 0
  high_index = 0

  for i in range(len(scores)):
    if scores[i] > high_var:
      high_var = scores[i]
      high_index = i

  print("\nHighest Score")
  print(f'{names[high_index]:<15}{high_var}')

def display_lowest(names, scores):
  low_var = 999
  low_index = 0

  for i in range(len(scores)):
    if scores[i] < low_var:
      low_var = scores[i]
      low_index = i

  print("\nLowest Score")
  print(f'{names[low_index]:<15}{low_var}')


last_names, exam_scores = load_data("students.txt")

display_students(last_names, exam_scores)
display_highest(last_names, exam_scores)
display_lowest(last_names, exam_scores)
