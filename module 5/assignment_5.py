"""
Devin wheeler
10/25/2026
Compare imperative, object-oriented, and functional solutions.
"""

# Imperative: use a loop and change the result list step by step.
def imperative(numbers):
    result = []
    for number in numbers:
        if number % 2 != 0: # Find odd numbers. 
            result.append(number ** 2)  # Square them and add them to the return list.
    return result


# Object-oriented: keep the data and the processing behavior in a class.
class NumberProcessor:
    def __init__(self, numbers):
        self.numbers = numbers  # Store the data in the object.

    def square_odds(self):
        result = []
        for number in self.numbers:
            if number % 2 != 0:
                result.append(number ** 2)
        return result


# Functional: use filter and map to transform data without changing the input.
def functional(numbers):
    odds = filter(lambda number: number % 2 != 0, numbers)  # Keep odd numbers.
    return list(map(lambda number: number ** 2, odds))  # Square each odd number.


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print("Original list:      ", numbers)
    print("Imperative result:  ", imperative(numbers))
    print("Object-oriented:    ", NumberProcessor(numbers).square_odds())
    print("Functional result:  ", functional(numbers))
