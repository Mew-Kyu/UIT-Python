def ham(**kwargs):
    """"""
    print(kwargs.get('a', 0))

def f(**kwargs):
    """"""
    a = kwargs.get('a', 0)
    b = kwargs.get('b', 0)
    c = kwargs.get('c', 0)
    d = kwargs.get('d', 0)

    if d == 0:
        print(f'Y = {a}X + {b}')
    elif c == 0:
        print(f'Y = {a}X^2 + {b}X')
    else:
        print(f'Y = {a}X^2 + {b}X + {c}')

if __name__ == '__main__':
    f(a=2, b=3) # y= 2X + 3
    f(a=2, b=3, c=4) # y = 2X^2 + 3X + 4
    f(a=2, b=3, c=4, d=5) # không có


    # ham()
    ham(a=1, b=2)
    ham(a=5)
    ham(b=6, c=8)