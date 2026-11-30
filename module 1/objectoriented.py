class GradeAnalyzer:
    def __init__(self, grades):
        # Strength: The grades are stored with the object that analyzes them.
        self.grades = grades

    # Strength: Each calculation has a clear and understandable method name.
    def get_count(self):
        return len(self.grades)

    def get_average(self):
        return sum(self.grades) / len(self.grades)

    def get_highest(self):
        return max(self.grades)

    def get_lowest(self):
        return min(self.grades)

    def get_passing_count(self):
        return sum(1 for grade in self.grades if grade >= 75)

    def get_failing_count(self):
        return self.get_count() - self.get_passing_count()

    def get_pass_rate(self):
        return (self.get_passing_count() / len(self.grades)) * 100

    def print_results(self):
        # Strength: The method names make the output easy to connect to the calculation being done.
        print("Grade Analysis Results:")
        print(f"Total students: {self.get_count()}")
        print(f"Average grade: {self.get_average():.1f}")
        print(f"Highest grade: {self.get_highest()}")
        print(f"Lowest grade: {self.get_lowest()}")
        print(f"Passing students: {self.get_passing_count()}")
        print(f"Failing students: {self.get_failing_count()}")
        print(f"Pass rate: {self.get_pass_rate():.1f}%")

        # Weakness: Several methods go through the same grades separately. This just adds a bunch of extra work.


def analyze_grades():
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]
    analyzer = GradeAnalyzer(grades)
    analyzer.print_results()


if __name__ == "__main__":
    analyze_grades()