# Taylor's theorem: f(x) = cos x about x0 = pi/4, evaluated at x = pi/3
import math
 
x0 = math.pi / 4
x = math.pi / 3
h = x - x0
true_value = math.cos(x)
 
 
def derivative(k, t):
    # derivatives of cos x repeat: cos, -sin, -cos, sin
    r = k % 4
    if r == 0:
        return math.cos(t)
    elif r == 1:
        return -math.sin(t)
    elif r == 2:
        return -math.cos(t)
    else:
        return math.sin(t)
 
 
s = 0.0
print("n\t Taylor value\t Error %")
for n in range(0, 7):
    s += derivative(n, x0) * h**n / math.factorial(n)
    error = abs(true_value - s) / abs(true_value) * 100
    print(f"{n}\t {s:.8f}\t {error:.6f}")
