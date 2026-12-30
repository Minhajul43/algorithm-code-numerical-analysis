# Fixed point iteration for cos x - x = 0, written as x = g(x) = cos x
import math
 
 
def g(x):
    return math.cos(x)
 
 
x = 0.5          # initial guess
tol = 1e-6
 
print("n\t x_n\t\t x_n+1")
for n in range(1, 101):
    x_new = g(x)
    print(f"{n}\t {x:.6f}\t {x_new:.6f}")
    if abs(x_new - x) < tol:
        x = x_new
        break
    x = x_new
print(f"\nRoot = {x:.6f}")
