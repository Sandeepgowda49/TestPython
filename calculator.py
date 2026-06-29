def add(a, b):
    """Add two numbers - similar to a FORM in ABAP"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

# Test the functions
if __name__ == "__main__":
    print(f"5 + 3 = {add(5, 3)}")
    print(f"5 - 3 = {subtract(5, 3)}")
