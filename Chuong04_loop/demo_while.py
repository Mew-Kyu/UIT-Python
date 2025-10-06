# Nhập n. Nếu n âm thì bắt nhập lại

n = float(input("Nhập n = "))

while n <= 0:
    n = float(input("Nhập n = "))

print("Giá trị n hợp lệ là:", n)