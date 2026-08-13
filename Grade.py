print("-------------------------------------------------------------------------------")
print("      STUDENT GRADE CALCULATOR")
print("-------------------------------------------------------------------------------")

choice = "Y"

while choice == "Y":

    name = input("\nEnter Student Name: ")
    student_id = input("Enter Student ID: ")

    while True:
        try:
            num = int(input("Enter Number of Subjects: "))
            if num > 0:
                break
            else:
                print("Enter a positive number.")
        except:
            print("Invalid input!")

    subjects = []
    marks = []

    for i in range(num):
        subject = input(f"\nEnter Subject {i+1} Name: ")

        while True:
            try:
                grade = float(input(f"Enter Marks for {subject}: "))
                if grade >= 0 and grade <= 100:
                    break
                else:
                    print("Marks should be between 0 and 100.")
            except:
                print("Invalid Marks!")

        subjects.append(subject)
        marks.append(grade)

    total = sum(marks)
    average = total / num
    highest = max(marks)
    lowest = min(marks)

    passed = 0
    for m in marks:
        if m >= 40:
            passed += 1

    failed = num - passed

    if average >= 90:
        grade = "A"
        remark = "Excellent"
    elif average >= 80:
        grade = "B"
        remark = "Very Good"
    elif average >= 70:
        grade = "C"
        remark = "Good"
    elif average >= 40:
        grade = "D"
        remark = "Needs Improvement"
    else:
        grade = "F"
        remark = "Fail"

    print()
    for i in range(3):
        for j in range(40):
            print("*", end="")
        print()

    print("\nSTUDENT REPORT")
    print("-------------------------------------------------------------------------------")
    print(f"Name : {name}")
    print(f"Student ID : {student_id}")
    print("-------------------------------------------------------------------------------")

    print(f"{'Subject':<15}{'Marks':<10}{'Status'}")

    for i in range(num):
        if marks[i] >= 40:
            status = "Pass"
        else:
            status = "Fail"

        print(f"{subjects[i]:<15}{marks[i]:<10}{status}")

    print("-------------------------------------------------------------------------------")
    print(f"Total Marks     : {total}")
    print(f"Average         : {average:.2f}")
    print(f"Highest Marks   : {highest}")
    print(f"Lowest Marks    : {lowest}")
    print(f"Passed Subjects : {passed}")
    print(f"Failed Subjects : {failed}")
    print(f"Overall Grade   : {grade}")
    print(f"Remarks         : {remark}")

    while True:
        choice = input("\nDo you want to calculate another student? (Y/N): ").upper()
        if choice == "Y" or choice == "N":
            break
        else:
            print("Please enter only Y or N.")
