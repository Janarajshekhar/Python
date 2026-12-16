
import numpy as np

# Input patterns
X = np.array([
    [1, 1],
    [1, -1],
    [-1, 1],
    [-1, -1]
])

# XOR output
T = np.array([-1, 1, 1, -1])

# Hidden neuron target values
T1 = np.array([-1, 1, 1, 1])  # OR
T2 = np.array([1, 1, 1, -1])  # NAND

# Activation function
def activation_function(z):
    if z >= 0:
        return 1
    else:
        return -1

# Initial weights and bias
w1 = np.array([0.05, 0.2])
b1 = 0.3

w2 = np.array([0.1, 0.2])
b2 = 0.15

alpha = 0.5

# Training hidden neurons
for target, w, b in [(T1, w1, b1), (T2, w2, b2)]:

    for epoch in range(100):
        error = 0

        for x, t in zip(X, target):

            z_in = np.dot(w, x) + b
            z = activation_function(z_in)

            if z != t:
                w += alpha * (t - z_in) * x
                b += alpha * (t - z_in)
                error += 1

        if error == 0:
            break

# Output layer weights
v1 = 0.5
v2 = 0.5
b3 = -0.5

# Testing XOR
print("XOR using MADALINE")
print("------------------")

for x in X:

    z_in1 = np.dot(w1, x) + b1
    z_in2 = np.dot(w2, x) + b2

    z1 = activation_function(z_in1)
    z2 = activation_function(z_in2)

    y_in = z1 * v1 + z2 * v2 + b3

    y = activation_function(y_in)

    print(x, "Output:", y)

print("\nFinal Weights:")
print("w1 =", w1)
print("b1 =", b1)
print("w2 =", w2)
print("b2 =", b2)
