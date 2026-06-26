#Problem 1
#Assign 10 last names to an array.

def display_names(names):
  print("\nStudent Last Names")
  for i in range(len(names)):
    print(names[i])

def display_reverse(names):
  print("\nStudent Last Names in Reverse Order")
  for i in range(len(names)-1, -1, -1):
    print(names[i])

last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
              "Garcia", "Miller", "Davis", "Rodriguez", "Wilson"]

display_names(last_names)
display_reverse(last_names)
