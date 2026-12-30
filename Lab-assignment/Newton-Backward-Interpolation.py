# Newton's backward interpolation: population in the year 2021
x = [1985, 1995, 2005, 2015, 2025]
y = [46, 66, 81, 93, 101]
xp = 2021
 
n = len(x)
h = x[1] - x[0]
 
# Difference table: d[k][i] = Delta^k y_i, and nabla^k y_n = d[k][n-1-k]
d = [y[:]]
for k in range(1, n):
    row = []
    for i in range(n - k):
        row.append(d[k - 1][i + 1] - d[k - 1][i])
    d.append(row)
 
print("Backward differences at the last point")
for k in range(1, n):
    print(f"nabla^{k} y_n = {d[k][n - 1 - k]}")
 
v = (xp - x[n - 1]) / h
result = y[n - 1]
term = 1.0
for k in range(1, n):
    term = term * (v + (k - 1)) / k      # v(v+1)...(v+k-1) / k!
    result += term * d[k][n - 1 - k]
 
print(f"\nv = {v}")
print(f"Population in {xp} = {result:.4f} million")
