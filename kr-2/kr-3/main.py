
from kr import sin


from pkg.module2 import foo as foo_from_m2

from pkg.subpkg2.module2 import g

if __name__ == "__main__":
    print("Завдання 1:", sin(1.57))
    print("Завдання 2:", foo_from_m2(5))
    print("Завдання 3:", g(10))
