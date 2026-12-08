todo = {
  "task1": "Complete the python project",
  "task2": "Submit the assignment",
  "task3": "Review the documentation",
  "task4": "Attend the meeting",
  "task5": "Prepare for the presentation"
}
def display_todo():
  print("To-Do List: ")
  for task, description in todo.items():
    print( f"- {task}: {description}" )

display_todo()

def add_task(task, description):
  todo[task] = description
  print(f"Task '{task}' added to the To-Do List.")

def remove_task(task):
  if task in todo:
    del todo[task]
    print(f"Task '{task}' has been removed from the to list")
  else:
    print(f"Task '{task}' does not exist in the list")


completed_tasks = []
def mark_task_completed(task):
   if task in todo:
      completed_tasks.append(task)
      del todo[task]
      print(f"Task '{task}' has been removed from the to list")
   else:
      print(f"Task '{task}' does not exist in the list")

print()
add_task("task6", "Do DSA also")
print()
remove_task("task2")
print()
mark_task_completed("task3")
display_todo()