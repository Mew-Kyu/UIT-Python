def init_vp(ma_nv, ho_ten, luong_cb, so_ngay):
    """Khởi tạo nhân viên văn phòng"""
    return {
        'ma_nv': ma_nv,
        'ho_ten': ho_ten,
        'luong_cb': luong_cb,
        'so_ngay': so_ngay,
        'luong_ht': 0,
        'loai': 'van_phong'
    }


def init_bh(ma_nv, ho_ten, luong_cb, so_sp):
    """Khởi tạo nhân viên bán hàng"""
    return {
        'ma_nv': ma_nv,
        'ho_ten': ho_ten,
        'luong_cb': luong_cb,
        'so_sp': so_sp,
        'luong_ht': 0,
        'loai': 'ban_hang'
    }


def init_data_dsnv(ds):
    """1. Khởi tạo dữ liệu các nhân viên"""
    ds.append(init_vp(123, "Nguyen Van A", 5_000_000, 23))
    ds.append(init_bh(124, "Nguyen Van B", 5_000_000, 567))
    ds.append(init_vp(125, "Le Thi C", 4_500_000, 20))
    ds.append(init_bh(126, "Tran Van D", 6_000_000, 300))
    ds.append(init_vp(127, "Pham Thi E", 7_000_000, 25))
    ds.append(init_bh(128, "Hoang Van F", 4_000_000, 800))


def print_ds_nv(ds):
    """2. Xuất các nhân viên"""
    print("\n=== DANH SÁCH NHÂN VIÊN ===")
    print(f"{'Mã NV':<8} {'Họ tên':<15} {'Lương CB':<12} {'Lương HT':<12}")
    print("-" * 50)
    for nv in ds:
        print(f"{nv['ma_nv']:<8} {nv['ho_ten']:<15} {nv['luong_cb']:<12,} {nv['luong_ht']:<12,}")


def tinh_luong_ht(ds):
    """3. Tính lương các nhân viên"""
    for nv in ds:
        if nv['loai'] == 'van_phong':
            nv['luong_ht'] = nv['luong_cb'] + nv['so_ngay'] * 150_000
        elif nv['loai'] == 'ban_hang':
            nv['luong_ht'] = nv['luong_cb'] + nv['so_sp'] * 18_000
    print("\n✓ Đã tính lương cho tất cả nhân viên")


def tim_nv_theo_ma(ds, ma_nv):
    """4. Tìm nhân viên theo mã nhân viên"""
    for nv in ds:
        if nv['ma_nv'] == ma_nv:
            return nv
    return None


def tim_nv_luong_cao_nhat(ds):
    """5. Tìm nhân viên có lương hàng tháng cao nhất"""
    if not ds:
        return None
    return max(ds, key=lambda x: x['luong_ht'])


def tim_nv_bh_luong_cb_thap_nhat(ds):
    """6. Tìm nhân viên bán hàng có lương cơ bản thấp nhất"""
    nv_ban_hang = [nv for nv in ds if nv['loai'] == 'ban_hang']
    if not nv_ban_hang:
        return None
    return min(nv_ban_hang, key=lambda x: x['luong_cb'])


def sap_xep_luong_ht_giam_dan(ds):
    """7. Sắp xếp nhân viên giảm dần theo lương hàng tháng"""
    return sorted(ds, key=lambda x: x['luong_ht'], reverse=True)


def sap_xep_so_sp_tang_dan(ds):
    """8. Sắp xếp nhân viên tăng dần theo số sản phẩm"""
    # Chỉ sắp xếp nhân viên bán hàng
    nv_ban_hang = [nv for nv in ds if nv['loai'] == 'ban_hang']
    return sorted(nv_ban_hang, key=lambda x: x['so_sp'])


def xep_loai_nv(ds):
    """9. Xếp loại nhân viên"""
    print("\n=== XẾP LOẠI NHÂN VIÊN ===")
    print(f"{'Mã NV':<8} {'Họ tên':<15} {'Lương HT':<12} {'Loại':<5}")
    print("-" * 45)
    for nv in ds:
        loai_xep = 'A' if nv['luong_ht'] >= 9_000_000 else 'B'
        print(f"{nv['ma_nv']:<8} {nv['ho_ten']:<15} {nv['luong_ht']:<12,} {loai_xep:<5}")


def in_nv_chi_tiet(nv):
    """In thông tin chi tiết một nhân viên"""
    if nv:
        print(f"Mã NV: {nv['ma_nv']}")
        print(f"Họ tên: {nv['ho_ten']}")
        print(f"Lương CB: {nv['luong_cb']:,} đ")
        print(f"Lương HT: {nv['luong_ht']:,} đ")
        if nv['loai'] == 'van_phong':
            print(f"Số ngày làm việc: {nv['so_ngay']}")
        else:
            print(f"Số sản phẩm: {nv['so_sp']}")
        print(f"Loại nhân viên: {nv['loai'].replace('_', ' ').title()}")
    else:
        print("Không tìm thấy nhân viên!")


def menu():
    """Hiển thị menu"""
    print("\n" + "=" * 50)
    print("        CHƯƠNG TRÌNH QUẢN LÝ NHÂN VIÊN")
    print("=" * 50)
    print("1. Xuất danh sách nhân viên")
    print("2. Tính lương các nhân viên")
    print("3. Tìm nhân viên theo mã")
    print("4. Tìm nhân viên có lương cao nhất")
    print("5. Tìm NV bán hàng có lương CB thấp nhất")
    print("6. Sắp xếp theo lương HT (giảm dần)")
    print("7. Sắp xếp NV bán hàng theo số SP (tăng dần)")
    print("8. Xếp loại nhân viên")
    print("0. Thoát")
    print("-" * 50)


if __name__ == '__main__':
    ds = []

    # Khởi tạo dữ liệu
    init_data_dsnv(ds)
    print("✓ Đã khởi tạo dữ liệu nhân viên")

    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn (0-8): ").strip()

        if choice == '1':
            print_ds_nv(ds)

        elif choice == '2':
            tinh_luong_ht(ds)

        elif choice == '3':
            try:
                ma_nv = int(input("Nhập mã nhân viên cần tìm: "))
                nv = tim_nv_theo_ma(ds, ma_nv)
                print("\n=== THÔNG TIN NHÂN VIÊN ===")
                in_nv_chi_tiet(nv)
            except ValueError:
                print("Mã nhân viên phải là số!")

        elif choice == '4':
            nv = tim_nv_luong_cao_nhat(ds)
            print("\n=== NHÂN VIÊN CÓ LƯƠNG CAO NHẤT ===")
            in_nv_chi_tiet(nv)

        elif choice == '5':
            nv = tim_nv_bh_luong_cb_thap_nhat(ds)
            print("\n=== NV BÁN HÀNG CÓ LƯƠNG CB THẤP NHẤT ===")
            in_nv_chi_tiet(nv)

        elif choice == '6':
            ds_sorted = sap_xep_luong_ht_giam_dan(ds)
            print("\n=== DANH SÁCH SAU KHI SẮP XẾP THEO LƯƠNG HT (GIẢM DẦN) ===")
            for nv in ds_sorted:
                print(f"{nv['ma_nv']:<8} {nv['ho_ten']:<15} {nv['luong_ht']:<12,}")

        elif choice == '7':
            ds_sorted = sap_xep_so_sp_tang_dan(ds)
            print("\n=== NV BÁN HÀNG SAU KHI SẮP XẾP THEO SỐ SP (TĂNG DẦN) ===")
            for nv in ds_sorted:
                print(f"{nv['ma_nv']:<8} {nv['ho_ten']:<15} {nv['so_sp']:<8}")

        elif choice == '8':
            xep_loai_nv(ds)

        elif choice == '0':
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0-8.")

        input("\nNhấn Enter để tiếp tục...")