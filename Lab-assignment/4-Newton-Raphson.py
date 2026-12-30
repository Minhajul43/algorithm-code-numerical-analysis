# Newton-Raphson method for f(x) = x sin x + cos x = 0
import math
 
 
def f(x):
    return x * math.sin(x) + math.cos(x)
 
 
def df(x):
    return x * math.cos(x)   # f'(x)
 
 
x = 3.0          # initial guess
tol = 1e-6
 
print("n\t x_n\t\t f(x_n)\t\t f'(x_n)\t\t x_n+1")
for n in range(1, 51):
    if df(x) == 0:
        print("f'(x) = 0, choose another initial guess")
        break
    x_new = x - f(x) / df(x)
    print(f"{n}\t {x:.6f}\t {f(x):.6f}\t {df(x):.6f}\t {x_new:.6f}")
    if abs(x_new - x) < tol:
        x = x_new
        break
    x = x_new
print(f"\nRoot = {x:.6f}")
