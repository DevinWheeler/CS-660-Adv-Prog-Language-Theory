from functools import reduce

PASSING_GRADE = 75

# Strength: The names are clear and make it easy to tell whats going on
calculate_count = len
calculate_sum = sum

# Weakness: Lambda functions are shorter, but regular functions are easier to understand.
calculate_average = lambda grades: sum(grades) / len(grades)
find_maximum = lambda grades: reduce(max, grades)
find_minimum = lambda grades: reduce(min, grades)

# Strength: The passing requirement is separated from the rest of the code.
is_passing = lambda grade: grade >= PASSING_GRADE

# Strength: Filtering keeps the passing calculation separate from the report.
count_passing = lambda grades: len(list(filter(is_passing, grades)))

# Weakness: This requires another pass through the grades, it could be done with also doing the count_passing.
count_failing = lambda grades: len(grades) - count_passing(grades)

calculate_pass_rate = lambda grades: (
    count_passing(grades) / len(grades)
) * 100


def create_analysis_functions():
    # Strength: Each report line is separated into its own operation.
    # Weakness: A list of lambda functions is less direct than a single function and can be harder to maintain or understand.
    return [
        lambda grades: f"Total students: {calculate_count(grades)}",
        lambda grades: f"Average grade: {calculate_average(grades):.1f}",
        lambda grades: f"Highest grade: {find_maximum(grades)}",
        lambda grades: f"Lowest grade: {find_minimum(grades)}",
        lambda grades: f"Passing students: {count_passing(grades)}",
        lambda grades: f"Failing students: {count_failing(grades)}",
        lambda grades: f"Pass rate: {calculate_pass_rate(grades):.1f}%"
    ]


def generate_report(grades):
    analysis_functions = create_analysis_functions()
    return list(map(lambda func: func(grades), analysis_functions))


def print_report(report_lines):
    print("Grade Analysis Results:")

    # Weakness: Using map() just to print values is harder to read than a normal loop or print statements because map is normally used to transform data.
    list(map(print, report_lines))


def analyze_grades():
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]
    report = generate_report(grades)
    print_report(report)


if __name__ == "__main__":
    analyze_grades()