# Newton's divided difference interpolation: estimate f(1.8)
x = [1.0, 1.3, 1.6, 2.0]
y = [2.718, 3.669, 4.953, 7.389]
xp = 1.8
 
n = len(x)
 
# Divided difference table: dd[k][i] = f[x_i, ..., x_(i+k)]
dd = [y[:]]
for k in range(1, n):
    row = []
    for i in range(n - k):
        row.append((dd[k - 1][i + 1] - dd[k - 1][i]) / (x[i + k] - x[i]))
    dd.append(row)
 
print("Divided difference table")
for i in range(n):
    line = f"{x[i]:.1f}"
    for k in range(n - i):
        line += f"\t{dd[k][i]:.6f}"
    print(line)
 
result = dd[0][0]
product = 1.0
for k in range(1, n):
    product = product * (xp - x[k - 1])      # (x-x0)(x-x1)...(x-x_k-1)
    result += product * dd[k][0]
 
print(f"\nf({xp}) = {result:.5f}")
