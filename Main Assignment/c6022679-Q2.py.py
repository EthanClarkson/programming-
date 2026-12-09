from sympy import *
from sympy.abc import x

g = sin(x**2 + 3) - exp(x) + 5*x**3 - 6*x**2 + 4
dg = diff(g, x)

solutions = []

for i in range(-20, 21):
    xn = i / 2
    n = 0
    while n < 50:
        gradient = dg.subs(x, xn).evalf()
        if gradient == 0:
            n = 50
        else:
            xn = (xn - g.subs(x, xn) / gradient).evalf()
            n = n + 1
    if abs(g.subs(x, xn).evalf()) < 10**-10:
        new = True
        for j in range(0, len(solutions)):
            if abs(solutions[j] - xn) < 10**-6:
                new = False
        if new:
            solutions.append(xn)

print("Solutions to sin(x^2 + 3) = e^x - 5x^3 + 6x^2 - 4:")
for j in range(0, len(solutions)):
    print(round(solutions[j], 6))
