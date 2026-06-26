#Problem 2
#Parallel arrays for last names and exam scores

def display_students(names, scores):
  print("\nStudent Scores")
  for i in range(len(names)):
    print(f'{names[i]:<15}{scores[i]}')

def display_reverse(names, scores):
  print("\nStudent Scores in Reverse Order")
  for i in range(len(names)-1, -1, -1):
    print(f'{names[i]:<15}{scores[i]}')


last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
              "Garcia", "Miller", "Davis", "Rodriguez", "Wilson"]

exam_scores = [88, 91, 76, 95, 83, 90, 87, 79, 98, 85]

display_students(last_names, exam_scores)
display_reverse(last_names, exam_scores)
