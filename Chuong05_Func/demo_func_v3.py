# Cho 2 số a, b => tính tổng, hiệu, tích

def tinh(a: int, b: float) -> tuple:
    tong = a + b
    hieu = a - b
    tich = a * b

    return tong, hieu, tich


if __name__ == '__main__':
    tg, h, tc = tinh(b=8, a=5)
    print(tg)
    print(h)
    print(tc)
    tinh(8, 5)