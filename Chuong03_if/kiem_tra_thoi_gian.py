import datetime

t = input("Nhập thời gian hh:mm:ss = ")

# Tách chuỗi thời gian
l = t.split(":")

if len(l) != 3:
    print(" Định dạng không hợp lệ! Vui lòng nhập theo định dạng hh:mm:ss")
elif not (l[0].isdigit() and l[1].isdigit() and l[2].isdigit()):
    print(" Lỗi: Vui lòng nhập số nguyên cho giờ, phút, giây")
else:
    # Chuyển đổi sang số nguyên
    gio = int(l[0])
    phut = int(l[1])
    giay = int(l[2])

    # Kiểm tra tính hợp lệ của từng thành phần
    if gio < 0 or gio > 23:
        print(f" Giờ không hợp lệ: {gio}. Giờ phải từ 0-23")
    elif phut < 0 or phut > 59:
        print(f" Phút không hợp lệ: {phut}. Phút phải từ 0-59")
    elif giay < 0 or giay > 59:
        print(f" Giây không hợp lệ: {giay}. Giây phải từ 0-59")
    else:
        # Nếu tất cả đều hợp lệ
        thoi_gian = datetime.time(gio, phut, giay)
        print(f"✅ Thời gian hợp lệ: {thoi_gian}")