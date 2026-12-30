import matplotlib.pyplot as plt
import numpy as np
 
# RK2 (Midpoint Method) for y' = f(x,y)
f = lambda x, y: x + y  # Example: y' = x + y
x0 = 0.0
y0 = 1.0
h = 0.1
N = 10
 
x = np.zeros(N + 1)
y = np.zeros(N + 1)
x[0] = x0
y[0] = y0
 
for i in range(N):
  k1 = h * f(x[i], y[i])
  k2 = h * f(x[i] + h / 2, y[i] + k1 / 2)
  y[i + 1] = y[i] + k2
  x[i + 1] = x[i] + h
 
# Display the results
print(' i\t x\t y ')
for i in range(N + 1):
  print(f'{i:2d} {x[i]:.2f} {y[i]:.6f}')
 
# Plot the solution
plt.plot(x, y, 'bo-', label='RK2 (Midpoint)')
plt.xlabel('x')
plt.ylabel('y')
plt.title('RK2 Method (Order 2)')
plt.grid(True)
plt.legend()
plt.show()
