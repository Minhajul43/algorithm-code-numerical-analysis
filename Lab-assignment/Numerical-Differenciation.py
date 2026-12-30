# Numerical differentiation using forward and backward differences
 
def difference_table(y):
    d = [y[:]]
    for k in range(1, len(y)):
        row = []
        for i in range(len(y) - k):
            row.append(d[k - 1][i + 1] - d[k - 1][i])
        d.append(row)
    return d
 
# ---- (a) Forward formula at x0 ----
y = [5.4680, 5.6665, 5.9264, 6.2551, 6.6601, 7.1488]   # x = 1.0, 1.1, ..., 1.5
h = 0.1
d = difference_table(y)
order = 3                                  # use differences up to Delta^3

# dy/dx = (1/h) [D - D^2/2 + D^3/3 - ...]
dy = 0.0
for k in range(1, order + 1):
    dy += (-1) ** (k + 1) * d[k][0] / k
dy = dy / h

# d2y/dx2 = (1/h^2) [D^2 - D^3 + 11/12 D^4 - ...]
c2 = [0, 0, 1, -1, 11 / 12, -5 / 6]
d2y = 0.0
for k in range(2, order + 1):
    d2y += c2[k] * d[k][0]
d2y = d2y / h**2
print(f"Forward : y'(1.0) = {dy:.4f}, y''(1.0) = {d2y:.4f}")


# ---- (b) Backward formula at xn ----
y = [0.0201, 0.0844, 0.3444, 1.0100, 2.3660, 4.7719]   # t = 1, 2, ..., 6
h = 1.0
d = difference_table(y)
n = len(y)
order = 5

# dy/dx = (1/h) [N + N^2/2 + N^3/3 + ...]
dy = 0.0
for k in range(1, order + 1):
    dy += d[k][n - 1 - k] / k
dy = dy / h
# d2y/dx2 = (1/h^2) [N^2 + N^3 + 11/12 N^4 + 5/6 N^5 + ...]

c2 = [0, 0, 1, 1, 11 / 12, 5 / 6]
d2y = 0.0
for k in range(2, order + 1):
    d2y += c2[k] * d[k][n - 1 - k]
d2y = d2y / h**2
print(f"Backward: x'(6) = {dy:.4f}, x''(6) = {d2y:.4f}")
