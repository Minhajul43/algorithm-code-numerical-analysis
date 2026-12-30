# Jacobi's iteration method
A = [[10.0, -2.0, -1.0, -1.0],
     [-2.0, 10.0, -1.0, -1.0],
     [-1.0, -1.0, 10.0, -2.0],
     [-1.0, -1.0, 2.0, 10.0]]
b = [3.0, 15.0, 27.0, -9.0]
n = 4
 
x = [0.0] * n                    # initial guess
print("k\t x1\t\t x2\t\t x3\t\t x4")
for k in range(1, 11):
    x_new = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(n):
            if j != i:
                s += A[i][j] * x[j]          # uses OLD values only
        x_new[i] = (b[i] - s) / A[i][i]
    x = x_new
    print(f"{k}\t {x[0]:.6f}\t {x[1]:.6f}\t {x[2]:.6f}\t {x[3]:.6f}")
