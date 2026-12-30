import math
 
 
def modified_euler(f, x0, y0, h, n):
  x, y = x0, y0
  print('x\t y')
  print(f'{x:.1f}\t {y:.6f}')
  for i in range(n):
    yp = y + h * f(x, y)  # predictor
    y = y + (h / 2) * (f(x, y) + f(x + h, yp))  # corrector
    x = x + h
    print(f'{x:.1f}\t {y:.6f}')
  return x, y
 
 
f = lambda x, y: y
modified_euler(f, 0.0, 1.0, 0.1, 10)
