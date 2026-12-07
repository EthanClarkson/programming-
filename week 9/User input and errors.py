need_input = True
while need_input:
    try:
        n = int(input("Please enter a positive integer: "))
        if n > 0:
            need_input = False
        else:
            print("Please enter a positive integer")
    except ValueError:
        print("Please enter a positive integer")

i = 0
while i**2<=n:
    if i % 2 == 0:
        print(i**2)
    i = i + 1
