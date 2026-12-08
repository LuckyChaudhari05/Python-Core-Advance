student1 = {
  "name": "Lucky Chaudhari",
  "Math": 90,
  "DSA": 85,
  "Java": 88
}

student2 = {
  "name": "Sachin Chaudhari",
  "Math": 70,
  "DSA": 75,
  "Java": 80
}

student3 = {
  "name": "Om Patil",
  "Math": 60,
  "DSA": 65,
  "Java": 70
}

def grade(student):
    total_marks = student["Math"] + student["DSA"] + student["Java"]
    print("Name: ", student["name"], "\nTotal Marks: ", total_marks, "Out of 300")

    percentage = (total_marks / 300) * 100
    print("Percentage: ", percentage, "%")

    if percentage >= 90:
      print("Grade: A")
    elif percentage >= 80:
      print("Grade: B")
    else:
      print("Grade: C")

    if total_marks >= 105:
      print("Result: Pass")
    else:
      print("Result: Fail")
    print()

grade(student1)
grade(student2)
grade(student3)