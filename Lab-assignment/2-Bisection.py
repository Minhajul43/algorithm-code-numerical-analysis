# Bisection method for f(x) = x sin x + cos x = 0 on [2, 3]
import math
 
 
def f(x):
    return x * math.sin(x) + math.cos(x)
 
 
a, b = 2.0, 3.0
tol = 1e-6
 
if f(a) * f(b) >= 0:
    print("f(a) and f(b) must have opposite signs")
else:
    print("n\t a\t\t b\t\t x\t\t f(x)")
    for n in range(1, 101):
        x = (a + b) / 2
        print(f"{n}\t {a:.6f}\t {b:.6f}\t {x:.6f}\t {f(x):.6f}")
        if f(a) * f(x) < 0:
            b = x
        else:
            a = x
        if (b - a) / 2 < tol:
            break
    print(f"\nRoot = {(a + b) / 2:.6f}")
