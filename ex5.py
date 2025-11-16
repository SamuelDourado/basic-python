input1: int = 5
input2: int = 10

x: int = input1
y: int = input2
x, y = y, x

print(f"x={x} y={y}")