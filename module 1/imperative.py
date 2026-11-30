def analyze_grades():
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

    # Strength: The variables clearly show which values are being tracked and are layed out at the top of the file.
    total = 0
    count = 0
    highest = grades[0]
    lowest = grades[0]
    passing_count = 0

    # Strength: The main control flow is easy to follow from top to bottom.
    for grade in grades:
        total += grade
        count += 1

        if grade > highest:
            highest = grade

        if grade < lowest:
            lowest = grade

        # Weakness: The passing grade is written directly into the logic. It would be beeter to place at the top of the file as a constant so it can be easily changed in one place.
        if grade >= 75:
            passing_count += 1

    average = total / count
    pass_rate = (passing_count / count) * 100

    # Added a failing count tthat did not exist before.
    failing_count = count - passing_count

    # Strength: The output is direct and easy to understand.
    print("Grade Analysis Results:")
    print(f"Total students: {count}")
    print(f"Average grade: {average:.1f}")
    print(f"Highest grade: {highest}")
    print(f"Lowest grade: {lowest}")
    print(f"Passing students: {passing_count}")
    print(f"Failing students: {failing_count}")
    print(f"Pass rate: {pass_rate:.1f}%")


if __name__ == "__main__":
    analyze_grades()