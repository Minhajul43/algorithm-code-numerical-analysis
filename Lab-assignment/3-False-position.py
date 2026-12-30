# False position method for f(x) = cos x - x = 0 on [0, 1]
import math
 
 
def f(x):
    return math.cos(x) - x
 
 
a, b = 0.0, 1.0
tol = 1e-4
x_old = 0.0
 
print("n\t a\t\t b\t\t x\t\t f(x)")
for n in range(1, 101):
    x = (a * f(b) - b * f(a)) / (f(b) - f(a))
    print(f"{n}\t {a:.6f}\t {b:.6f}\t {x:.6f}\t {f(x):.6f}")
    if n > 1 and abs(x - x_old) < tol:
        break
    if f(a) * f(x) < 0:
        b = x
    else:
        a = x
    x_old = x
print(f"\nRoot = {x:.6f}")
