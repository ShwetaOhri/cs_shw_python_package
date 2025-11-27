class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __sub__(self, other):
        return Number(self.value - other.value)

    def __mul__(self, other):
        return Number(self.value * other.value)

    def __truediv__(self, other):
        return Number(self.value / other.value) 

    def __lt__(self, other):
        return self.value < other.value

    def __gt__(self, other):
        return self.value > other.value

    def __eq__(self, other):
        return self.value == other.value

    def __str__(self):
        return str(self.value)

# Example usage
a = Number(10)
b = Number(5)

print("Add:", a + b)       # calls __add__
print("Sub:", a - b)       # calls __sub__
print("Mul:", a * b)       # calls __mul__
print("Div:", a / b)       # calls __truediv__
print("Less than:", a < b) # calls __lt__
print("Greater than:", a > b) # calls __gt__
print("Equal:", a == b)    # calls __eq__
