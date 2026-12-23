import numpy as np

def activation_function(z):
    if z >= 0 :
        return 1
    else :
        return -1
    # return 1 if z >= 0 else -1

X = np.array([
    [1,1],
    [1,-1], 
    [-1,1], 
    [-1,-1]
])
t = np.array([-1, 1, 1, -1])

w11, w21, b1 = 0.05, 0.2, 0.3
w12, w22, b2 = 0.1, 0.2, 0.15
v1, v2, b3 = 0.5, 0.5, 0.5
alpha = 0.5
i = 0

while True:
    i += 1
    for (x1, x2), target in zip(X, t):
        Z_in1 = w11*x1 + w21*x2 + b1
        Z_in2 = w12*x1 + w22*x2 + b2
        Z1 = activation_function(Z_in1)
        Z2 = activation_function(Z_in2)

        Y_in = Z1*v1 + Z2*v2 + b3
        Y = activation_function(Y_in)

        if Y != target and target == -1:
            if Z_in1 >= 0:
                w11 += alpha * (target - Z_in1) * x1
                w21 += alpha * (target - Z_in1) * x2
                b1 += alpha * (target - Z_in1)
            if Z_in2 >= 0:
                w12 += alpha * (target - Z_in2) * x1
                w22 += alpha * (target - Z_in2) * x2
                b2 += alpha * (target - Z_in2)
        elif Y != target and target == 1:
            if abs(Z_in1) < abs(Z_in2):
                w11 += alpha * (target - Z_in1) * x1
                w21 += alpha * (target - Z_in1) * x2
                b1 += alpha * (target - Z_in1)
            else:
                w12 += alpha * (target - Z_in2) * x1
                w22 += alpha * (target - Z_in2) * x2
                b2 += alpha * (target - Z_in2)

    print(f"\nIteration {i} :")
    print(f"w11 = {w11:.4f}, w21 = {w21:.4f}, b1 = {b1:.4f}")
    print(f"w12 = {w12:.4f}, w22 = {w22:.4f}, b2 = {b2:.4f}")

    if Y == target:
        print("\nTraining stopped: Error condition satisfied.")
        break

print("\nFinal XOR Gate Output:")
for x1, x2 in X:
    Z1 = activation_function(w11*x1 + w21*x2 + b1)
    Z2 = activation_function(w12*x1 + w22*x2 + b2)
    Y_in = Z1*v1 + Z2*v2 + b3
    print(f"({x1} , {x2}) --> Y_in={Y_in:.4f} --> output={activation_function(Y_in)}")
