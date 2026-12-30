# Newton's forward interpolation: find tan(0.12)
x = [0.10, 0.15, 0.20, 0.25, 0.30]
y = [0.1003, 0.1511, 0.2027, 0.2553, 0.3093]
xp = 0.12
 
n = len(x)
h = x[1] - x[0]
 
# Forward difference table: d[k][i] = (Delta^k y)_i
d = [y[:]]
for k in range(1, n):
    row = []
    for i in range(n - k):
        row.append(d[k - 1][i + 1] - d[k - 1][i])
    d.append(row)
 
print("Forward difference table")
for i in range(n):
    line = f"{x[i]:.2f}"
    for k in range(n - i):
        line += f"\t{d[k][i]:.4f}"
    print(line)
 
u = (xp - x[0]) / h
result = y[0]
term = 1.0
for k in range(1, n):
    term = term * (u - (k - 1)) / k      # u(u-1)...(u-k+1) / k!
    result += term * d[k][0]
 
print(f"\nu = {u}")
print(f"Value at x = {xp} is {result:.5f}")
