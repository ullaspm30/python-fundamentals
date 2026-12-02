# Example of using functions as modules

def calculate_area(length, width):
    return length * width

def calculate_perimeter(length, width):
    return 2 * (length + width)

if __name__ == "__main__":
    length = 10
    width = 5
    print("Area:", calculate_area(length, width))
    print("Perimeter:", calculate_perimeter(length, width))