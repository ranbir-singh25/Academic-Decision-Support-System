def get_input():
    try:
        name = input("Enter student name: ")
        attendance = float(input("Enter attendance percentage: "))
        marks = float(input("Enter internal marks (out of 100): "))
        cgpa = float(input("Enter previous semester CGPA: "))
        return name, attendance, marks, cgpa
    except:
        print("Invalid input! Please enter numbers only.")
        return None, None, None, None


def analyze(attendance, marks, cgpa):
    risk = 0

    if attendance < 75:
        print("- Attendance is below 75%")
        risk = risk + 1

    if marks < 40:
        print("- Internal marks are low")
        risk = risk + 1

    if cgpa < 6:
        print("- CGPA is low")
        risk = risk + 1

    return risk


def main():
    print("=== Academic Decision Support System ===")

    name, attendance, marks, cgpa = get_input()

    if name is None:
        return

    print("\n--- Academic Analysis ---")
    risk_count = analyze(attendance, marks, cgpa)

    print("\n--- Final Decision ---")

    if risk_count == 0:
        status = "SAFE"
        advice = "You are doing well. Keep it up."
    elif risk_count == 1:
        status = "LOW RISK"
        advice = "Improve the highlighted area."
    elif risk_count == 2:
        status = "AT RISK"
        advice = "Immediate improvement required."
    else:
        status = "HIGH RISK"
        advice = "Serious academic attention needed."

    print("Status:", status)
    print("Advice:", advice)

    #file handling
    file = open("academic_report.txt", "a")
    file.write("Name: " + name + "\n")
    file.write("Attendance: " + str(attendance) + "%\n")
    file.write("Marks: " + str(marks) + "\n")
    file.write("CGPA: " + str(cgpa) + "\n")
    file.write("Status: " + status + "\n")
    file.write("---------------------------\n")
    file.close()
    # ------------------------------------

    print("\nResult saved successfully!")


main()