stud_name = input("Student's name: ")
subject = int(input("Number of subjects: "))
record = []
for i in range(1, subject+1):
    subject_name = input(f"Enter name of subject {i}: ")
    mark = int(input(f"Enter mark for subject {i}: "))
    record.append((subject_name, mark))
print(f"""===== {stud_name}'s Marks =====
Total Subjects : {len(record)}
------------------------------
Total Marks     : {sum(record)}
Average Marks   : {sum(record) / len(record) if record else 0}
Highest Mark    : {max(record) if record else 0}
Lowest Mark     : {min(record) if record else 0}
Results         : {"Pass" if all(mark >= 40 for mark in record) else "Fail"}
===========================""")
