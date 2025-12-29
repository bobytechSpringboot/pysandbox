"""Example linear equation solver and printer."""


def print_linear_equation():
    """Print and solve a linear equation: 2x + 3 = 11"""
    print("Linear Equation Example")
    print("=" * 40)
    
    # Equation: 2x + 3 = 11
    print("\nEquation: 2x + 3 = 11")
    
    # Solve: 2x = 11 - 3 => 2x = 8 => x = 4
    coefficient = 2
    constant = 3
    result = 11
    
    x = (result - constant) / coefficient
    
    print(f"Solution: x = {x}")
    
    # Verify
    verification = coefficient * x + constant
    print(f"Verification: 2({x}) + 3 = {verification}")
    
    # Show another example
    print("\n" + "=" * 40)
    print("\nAnother example: 3x - 5 = 10")
    
    coefficient2 = 3
    constant2 = -5
    result2 = 10
    
    x2 = (result2 - constant2) / coefficient2
    
    print(f"Solution: x = {x2}")
    print(f"Verification: 3({x2}) - 5 = {coefficient2 * x2 + constant2}")


if __name__ == "__main__":
    print_linear_equation()
