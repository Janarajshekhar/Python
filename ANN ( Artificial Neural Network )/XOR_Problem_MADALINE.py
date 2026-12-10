import numpy as np

X = np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
t = np.array([-1,1,1,-1])
W = np.array([[0.05,0.1],[0.2,0.2]])
b = np.array([0.3,0.3])
v1 = v2 = b3 = 0.5
a = 0.1

f = lambda x: np.where(x >= 0, 1, -1)

for e in range(100):
    error = 0
    for x, target in zip(X, t):
        zin = b + W.T @ x
        z = f(zin)
        y = f(b3 + z @ [v1,v2])
        if y != target:
            error += 1
            j = np.argmin(abs(zin)) if target == 1 else np.where(zin > 0)[0]
            for k in np.atleast_1d(j):
                d = a * (target - zin[k])
                W[:,k] += d*x
                b[k] += d
    if error == 0: break

print("Epoch:", e+1)
for x in X:
    z = f(b + W.T @ x)
    print(f(x), "Output:", f(b3 + z @ [v1,v2]))