# 4. Write a class ‘Complex’ to represent complex numbers, along with overloaded 
# operators ‘+’ and ‘*’ which adds and multiplies them.
class Complex:
    def __init__(self, r, i):
        self.r = r  # real part
        self.i = i  # imaginary part

    def __add__(self, c2):
        # (a + bi) + (c + di) = (a + c) + (b + d)i
        return Complex(self.r + c2.r, self.i + c2.i)

    def __mul__(self, c2):
        # (a + bi) * (c + di) = (ac - bd) + (ad + bc)i
        real_part = self.r * c2.r - self.i * c2.i
        imag_part = self.r * c2.i + self.i * c2.r
        return Complex(real_part, imag_part)

    def __str__(self):
        # nicely format as "a + bi"
        return f"{self.r}+{self.i}i"

# Example usage:
c1 = Complex(1, 2)  # 1 + 2i
c2 = Complex(3, 4)  # 3 + 4i

print(f"c1 + c2 = {c1 + c2}")  # calls __add__, prints 4+6i
print(f"c1 * c2 = {c1 * c2}")  # calls __mul__, prints -5+10i
