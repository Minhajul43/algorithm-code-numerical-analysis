# Euler's method using for loop
def euler(f, x0, y0, h, n):
    x = x0
    y = y0
    print("  x\t\t y")
    print("-----------------")
    print(f"{x:.4f}\t{y:.6f}")
    for i in range(n):              # for loop
        y = y + h * f(x, y)         # Euler update
        x = x + h
        print(f"{x:.4f}\t{y:.6f}")
    return x, y
 
 
# Define the differential equation
f = lambda x, y: y
x0, y0, h, n = 0.0, 1.0, 0.1, 10
 
# Call the function
euler(f, x0, y0, h, n)
