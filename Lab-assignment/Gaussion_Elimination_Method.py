# Gauss Elimination Method using for loop
n = 3
A = [[2.0, 1.0, 1.0, 8.0], [1.0, 3.0, 1.0, 14.0], [1.0, 1.0, 4.0, 22.0]]
 
# Forward Elimination
for i in range(n):
  pivot = A[i][i]
  for j in range(i + 1, n):
    factor = A[j][i] / pivot
    for k in range(i, n + 1):
      A[j][k] = A[j][k] - factor * A[i][k]
 
# Back Substitution
x = [0.0] * n
for i in range(n - 1, -1, -1):
  s = 0.0
  for j in range(i + 1, n):
    s += A[i][j] * x[j]
  x[i] = (A[i][n] - s) / A[i][i]
 
# Display the solution
print('Solution:')
for i in range(n):
  print(f'x{i+1} = {x[i]:.4f}')
