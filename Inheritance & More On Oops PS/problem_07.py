# 7. Override the __len__() method on vector of problem 5 to display the dimension of the 
# vector.class Vector:
class Vector:
    def __init__(self, components):
        self.components = components

    def __len__(self):
        return len(self.components)

v = Vector([1, 2, 3])
print(len(v))  # → 3
