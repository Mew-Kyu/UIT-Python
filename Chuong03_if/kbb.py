import random as r

nguoi = input("Người ra (kéo/búa/bao): ").lower().strip()

# Kiểm tra đầu vào hợp lệ
while nguoi not in ("kéo", "búa", "bao"):
    nguoi = input("Ra không hợp lệ, người ra (kéo/búa/bao): ").lower().strip()

# Máy chọn ngẫu nhiên
may = r.choice(['kéo', 'búa', 'bao'])
print("Máy ra:", may)
print("\tKết quả:")
# So sánh và xác định kết quả
if nguoi == may:
    print("\tHòa!")
elif (nguoi == 'kéo' and may == 'bao') or \
        (nguoi == 'búa' and may == 'kéo') or \
        (nguoi == 'bao' and may == 'búa'):
    print("\tBạn thắng!")
else:
    print("\tMáy thắng!")