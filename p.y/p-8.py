def func(divideby):
    try:
        return 42/divideby
    except ZeroDivisionError:
         print("Invalid argument")
print(func(21))
print(func(2))
print(func(0))
print(func(1))
