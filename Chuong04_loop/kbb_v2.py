import random

player_score = 0  # điểm người
computer_score = 0  # điểm máy
history = []  # lưu lịch sử từng lượt
round_num = 1

while True:
    print(f"\nLần {round_num}")
    player = input("Người ra (kéo/búa/bao): ").lower().strip()

    # kiểm tra hợp lệ
    if player not in ("kéo", "búa", "bao"):
        print("Lựa chọn không hợp lệ, thử lại!")
        continue

    computer = random.choice(["kéo", "búa", "bao"])
    print("Máy ra:", computer)

    # xác định kết quả & cập nhật điểm
    if player == computer:
        result = "Hòa"
        player_score += 0.5
        computer_score += 0.5
    elif (player == "kéo" and computer == "bao") or \
            (player == "búa" and computer == "kéo") or \
            (player == "bao" and computer == "búa"):
        result = "Người thắng"
        player_score += 1
    else:
        result = "Máy thắng"
        computer_score += 1

    print("=> Kết quả:", result)
    print("Điểm người:", player_score, "Điểm máy:", computer_score)

    # lưu lịch sử
    history.append((round_num, player, computer, result))
    round_num += 1

    # kiểm tra điều kiện kết thúc: ai hơn 2 điểm thì thắng
    if abs(player_score - computer_score) >= 2:
        break

# tổng kết
print("\n" + "=" * 50)
print("GAME KẾT THÚC!")
print("=" * 50)

if player_score > computer_score:
    chung_cuoc = "Người thắng"
elif player_score < computer_score:
    chung_cuoc = "Máy thắng"
else:
    chung_cuoc = "Hòa"

print(f"Kết quả chung cuộc: {chung_cuoc}")
print(f"Tỷ số cuối: Người {player_score} - {computer_score} Máy")

print("\n" + "=" * 50)
print("LỊCH SỬ TOÀN BỘ TRẬN ĐẤU:")
print("=" * 50)
for r, p, c, res in history:
    print(f"Lần {r}: Người {p} - Máy {c} => {res}")
print("=" * 50)