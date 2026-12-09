import numpy as np
from sympy import *
from sympy.abc import x

data = np.genfromtxt("input.csv", delimiter=",")

a1 = data[0,0]
a2 = data[1,0]
a3 = data[2,0]
a4 = data[3,0]
a5 = data[4,0]

f = a1 * cos(a2 * x + a3) + a4 * exp(-a5 * x)

print(f"f(x) = {f}")
print(f"(a)(i) f(7) = {f.subs(x, 7).evalf()}")
print(f"(a)(ii) d^2f/dx^2 = {diff(f, x, 2)}")
print(f"(a)(iii) integral of f(x) from pi to 2*sqrt(10) = {integrate(f, [x, pi, 2*10**0.5]).evalf()}")

A = np.array([data[:,1], data[:,2], data[:,3], data[:,4], data[:,5]]).T

print("A =")
print(A)

print("(b)(i) A^4 =")
print(np.linalg.matrix_power(A, 4))

det_A = np.linalg.det(A)
print(f"(b)(ii) det(A) = {det_A}")

if round(det_A, 10) != 0:
    print("(b)(iii) A^-1 =")
    print(np.linalg.inv(A))
else:
    print("(b)(iii) A^-1 does not exist because det(A) = 0")

l, v = np.linalg.eig(A)
print("(b)(iv) Eigenvalues of A:")
print(l)
print("(b)(v) Eigenvectors of A (each column matches the eigenvalue in the same position):")
print(v)
