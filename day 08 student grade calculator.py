def get_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
    
def get_stats(marks):
    total = sum(marks)
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    return total, average, highest, lowest

def print_report(name, marks):
    total, average, highest, lowest = get_stats(marks)
    grade = get_grade(average)
    print("=================================")
    print(f"Report for {name}:")
    print(f"Total Marks      : {total}")
    print(f"Average Marks    : {average:.2f}")
    print(f"Highest Mark     : {highest}")
    print(f"Lowest Mark      : {lowest}")
    print(f"Grade            : {grade}")
    print("=================================")

def main():
    name  = input("Enter the student's name: ")
    marks = []

    for i in range(1, 6):
        mark = float(input(f"Enter mark for subject {i}: "))
        print(f"  Subject {i}  : {mark}  -> {get_grade(mark)}")
        marks.append(mark)

    print_report(name, marks)
if __name__ == "__main__":
    main()

