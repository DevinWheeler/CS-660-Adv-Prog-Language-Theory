def typing_example():
    x = 10
    y = "20"

    print(x + int(y))  # Convert string to integer


def example_1():
    x = "outer"
    
    def inner():
        print(f"Inner sees: {x}") # Uses x from outer function
    
    inner()
    print(f"Outer has: {x}")

def example_2():
    x = 10
    
    def middle():
        x = 20
        
        def inner():
            print(f"Inner sees: {x}") # Uses x from middle function
        
        inner()
        print(f"Middle has: {x}")
    
    middle()
    print(f"Outer has: {x}") # Uses x from outer function

def example_3():
    count = 0
    
    def increment():
        nonlocal count # Modifys count from enclosing function
        count += 1
        return count
    
    def get_counter():
        def counter():
            return increment()
        return counter
    
    my_counter = get_counter()
    print(my_counter())
    print(my_counter())
    print(count)

def example_4():
    name = "global"
    
    def outer():
        name = "outer"
        
        def inner():
            name = "inner"
            print(f"Inner: {name}") # Uses name from inner function
        
        inner()
        print(f"Outer: {name}") # Uses name from outer function
    
    outer()
    print(f"Global: {name}") # Uses name from global scope

def dynamic_example():
    x = 10

    def inner(x):
        print(f"Inner sees: {x}")  # Uses value passed by caller

    def middle():
        x = 20
        inner(x)  # Pass middle's x to inner

    middle()
    print(f"Outer has: {x}")

if __name__ == "__main__":
    print("Dynamic Example:")
    dynamic_example()

    print()

    print("Typing Example:")
    typing_example()

    print("Example 1:")
    example_1()
    
    print("\nExample 2:")
    example_2()
    
    print("\nExample 3:")
    example_3()
    
    print("\nExample 4:")
    example_4()