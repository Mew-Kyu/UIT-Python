import random

# Khởi tạo game
num_players = random.randint(8, 20)
print(f"🎮 GAME KÉO BÚA BAO - {num_players} NGƯỜI CHƠI")
print("=" * 60)

# Tạo danh sách người chơi
players = []
for i in range(num_players):
    players.append({
        'id': i + 1,
        'name': f"Người {i + 1}",
        'score': 0,
        'active': True
    })

history = []
round_num = 1

while True:
    print(f"\n{'=' * 20} VÒNG {round_num} {'=' * 20}")

    # Lọc người chơi còn hoạt động
    active_players = [p for p in players if p['active']]

    if len(active_players) < 2:
        print("Chỉ còn 1 người chơi hoặc ít hơn. Game kết thúc!")
        break

    # Tất cả người chơi ra tay
    round_choices = {}
    for player in active_players:
        choice = random.choice(["keo", "bua", "bao"])
        round_choices[player['id']] = choice
        print(f"{player['name']}: {choice}")

    # Xác định kết quả vòng này
    choices = list(round_choices.values())
    unique_choices = set(choices)

    if len(unique_choices) == 1:
        # Tất cả ra giống nhau - hòa
        result = "Tất cả hòa"
        for player in active_players:
            player['score'] += 0.5
    elif len(unique_choices) == 3:
        # Có cả 3 loại - hòa
        result = "Có cả 3 loại - hòa"
        for player in active_players:
            player['score'] += 0.5
    else:
        # Có 2 loại - xác định thắng thua
        choice_list = list(unique_choices)
        choice1, choice2 = choice_list[0], choice_list[1]

        # Xác định ai thắng
        if (choice1 == "keo" and choice2 == "bao") or \
                (choice1 == "bao" and choice2 == "keo"):
            winner_choice = "keo"
        elif (choice1 == "bua" and choice2 == "keo") or \
                (choice1 == "keo" and choice2 == "bua"):
            winner_choice = "bua"
        else:  # bao vs bua
            winner_choice = "bao"

        # Cập nhật điểm
        winners = []
        losers = []
        for player in active_players:
            if round_choices[player['id']] == winner_choice:
                player['score'] += 1
                winners.append(player['name'])
            else:
                losers.append(player['name'])

        result = f"{winner_choice.upper()} thắng: {', '.join(winners)}"

    print(f"=> Kết quả: {result}")

    # Hiển thị bảng điểm hiện tại
    print("\n📊 BẢNG ĐIỂM HIỆN TẠI:")
    active_players.sort(key=lambda x: x['score'], reverse=True)
    for i, player in enumerate(active_players):
        print(f"{i + 1:2d}. {player['name']:<10} {player['score']:4.1f} điểm")

    # Lưu lịch sử
    history.append({
        'round': round_num,
        'choices': round_choices.copy(),
        'result': result,
        'scores': {p['id']: p['score'] for p in active_players}
    })

    # Kiểm tra điều kiện kết thúc
    scores = [p['score'] for p in active_players]
    max_score = max(scores)
    second_max = sorted(scores, reverse=True)[1] if len(scores) > 1 else 0

    if max_score - second_max >= 2:
        print(f"\n🏆 Có người đạt được khoảng cách 2 điểm!")
        break

    round_num += 1
    input("\nNhấn Enter để tiếp tục...")

# Tổng kết
print("\n" + "=" * 60)
print("🏁 GAME KẾT THÚC!")
print("=" * 60)

# Xác định thứ hạng cuối
final_players = [p for p in players if p['active']]
final_players.sort(key=lambda x: x['score'], reverse=True)

print("🏆 BẢNG XẾP HẠNG CUỐI:")
for i, player in enumerate(final_players):
    if i == 0:
        print(f"🥇 {player['name']:<10} {player['score']:4.1f} điểm - CHIẾN THẮNG!")
    elif i == 1:
        print(f"🥈 {player['name']:<10} {player['score']:4.1f} điểm")
    elif i == 2:
        print(f"🥉 {player['name']:<10} {player['score']:4.1f} điểm")
    else:
        print(f"{i + 1:2d}. {player['name']:<10} {player['score']:4.1f} điểm")

print("\n" + "=" * 60)
print("📜 LỊCH SỬ TOÀN BỘ TRẬN ĐẤU:")
print("=" * 60)

for round_data in history:
    print(f"\nVòng {round_data['round']}:")
    # Hiển thị lựa chọn
    for player_id, choice in round_data['choices'].items():
        player_name = f"Người {player_id}"
        print(f"  {player_name}: {choice}")
    print(f"  => {round_data['result']}")

    # Hiển thị điểm sau vòng này
    print("  Điểm sau vòng này:")
    sorted_scores = sorted(round_data['scores'].items(), key=lambda x: x[1], reverse=True)
    for player_id, score in sorted_scores:
        player_name = f"Người {player_id}"
        print(f"    {player_name}: {score:.1f}")

print("=" * 60)