import matplotlib.pyplot as plt
import numpy as np
 
# 1. Define ODE: dy/dx = f(x, y), y(x0) = y0
f = lambda x, y: x + y
 
x0 = 0.0
y0 = 1.0
x_end = 1.0
h = 0.1
# Ensure N is an exact integer
N = int(round((x_end - x0) / h))
 
x = np.zeros(N + 1, dtype=float)
y = np.zeros(N + 1, dtype=float)
x[0] = x0
y[0] = y0
 
# 2. RK4 Loop
for i in range(N):
  k1 = h * f(x[i], y[i])
  k2 = h * f(x[i] + h / 2.0, y[i] + k1 / 2.0)
  k3 = h * f(x[i] + h / 2.0, y[i] + k2 / 2.0)
  k4 = h * f(x[i] + h, y[i] + k3)
 
  y[i + 1] = y[i] + (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0
  x[i + 1] = x[i] + h
 
# 3. Print Table
print('   x\t\t   y')
print('-' * 26)
for i in range(N + 1):
  print(f'{x[i]:.4f}\t\t{y[i]:.6f}')
 
# 4. Plot Solution
plt.plot(x, y, 'bo-', label='RK4 Solution')
plt.xlabel('x')
plt.ylabel('y')
plt.title("RK4 Method for y' = x + y")
plt.grid(True)
plt.legend()
plt.show()
