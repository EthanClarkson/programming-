def f(x,y):
    return 2*x**2*y

x0 = 0
y0 = 1
h = 0.05
num_steps = 20

xn = x0
yn = y0
for i in range(0,num_steps):
    xnext = xn + h
    ynext = yn + h*f(xn,yn)
    print(f"x = {xnext}, y = {ynext}")
    xn = xnext
    yn = ynext
