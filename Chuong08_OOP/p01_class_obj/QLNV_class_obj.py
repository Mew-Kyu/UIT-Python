class NVVanPhong:
    def __init__(self, ma_nv, ho_ten, luong_cb, so_ng):
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.luong_cb = luong_cb
        self.so_ng = so_ng
        self.luong_ht = 0

    def tinh_luong_ht(self):
        """Tính lương hằng tháng cho nhân viên văn phòng"""
        self.luong_ht = self.luong_cb + self.so_ng * 150_000

    def in_nv_vp(self):
        print(f"[{self.ma_nv}, {self.ho_ten}, {self.luong_cb:,}, {self.so_ng}, {self.luong_ht:,}]")


class NVBanHang:
    def __init__(self, ma_nv, ho_ten, luong_cb, so_sp):
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.luong_cb = luong_cb
        self.so_sp = so_sp
        self.luong_ht = 0

    def tinh_luong_ht(self):
        """Tính lương hằng tháng cho nhân viên bán hàng"""
        self.luong_ht = self.luong_cb + self.so_sp * 18_000

    def in_nv_bh(self):
        print(f"[{self.ma_nv}, {self.ho_ten}, {self.luong_cb:,}, {self.so_sp}, {self.luong_ht:,}]")


class CongTy:
    def __init__(self, ma_ct, ten_ct):
        self.ma_ct = ma_ct
        self.ten_ct = ten_ct
        self.ds_nv = []

    def init_ds_nv(self):
        """Khởi tạo dữ liệu các nhân viên"""
        nv1 = NVVanPhong(123, 'Nguyễn Văn A', 6_000_000, 23)
        nv2 = NVBanHang(124, 'Nguyễn Văn B', 7_000_000, 25)
        nv3 = NVVanPhong(125, 'Nguyễn Văn C', 5_500_000, 25)
        nv4 = NVBanHang(126, 'Nguyễn Thị D', 6_500_000, 30)

        self.ds_nv.extend([nv1, nv2, nv3, nv4])

    def print_ds_nv(self):
        """In danh sách nhân viên"""
        print("\n=== DANH SÁCH NHÂN VIÊN ===")
        for nv in self.ds_nv:
            if isinstance(nv, NVVanPhong):
                nv.in_nv_vp()
            elif isinstance(nv, (NVBanHang, )):
                nv.in_nv_bh()

    def tinh_luong_ht(self):
        """Tính lương hằng tháng cho tất cả nhân viên"""
        for nv in self.ds_nv:
            nv.tinh_luong_ht()
        print("\n✓ Đã tính lương hằng tháng cho tất cả nhân viên")

    def tim_nv_theo_ma(self, ma_nv):
        """Tìm nhân viên theo mã nhân viên"""
        for nv in self.ds_nv:
            if nv.ma_nv == ma_nv:
                print(f"\n=== THÔNG TIN NHÂN VIÊN MÃ {ma_nv} ===")
                if isinstance(nv, NVVanPhong):
                    nv.in_nv_vp()
                else:
                    nv.in_nv_bh()
                return nv
        print(f"\nKhông tìm thấy nhân viên có mã {ma_nv}")
        return None

    def tim_luong_ht_cao_nhat(self):
        """Tìm nhân viên có lương hằng tháng cao nhất"""
        if not self.ds_nv:
            return None

        nv_max = max(self.ds_nv, key=lambda nv: nv.luong_ht)
        print(f"\n=== NHÂN VIÊN CÓ LƯƠNG HẰNG THÁNG CAO NHẤT ===")
        print(f"Lương cao nhất: {nv_max.luong_ht:,} VNĐ")
        if isinstance(nv_max, NVVanPhong):
            nv_max.in_nv_vp()
        else:
            nv_max.in_nv_bh()
        return nv_max

    def cap_nhat_luong_cb(self, ma_nv, luong_cb_moi):
        """Cập nhật lương cơ bản theo mã nhân viên"""
        nv = self.tim_nv_theo_ma_internal(ma_nv)
        if nv:
            luong_cu = nv.luong_cb
            nv.luong_cb = luong_cb_moi
            nv.tinh_luong_ht()  # Tính lại lương hằng tháng
            print(f"\n✓ Đã cập nhật lương cơ bản của NV {ma_nv}: {luong_cu:,} → {luong_cb_moi:,} VNĐ")
            return True
        return False

    def cap_nhat_so_ngay_lv(self, ma_nv, so_ngay_moi):
        """Cập nhật số ngày làm của nhân viên văn phòng theo mã nhân viên"""
        nv = self.tim_nv_theo_ma_internal(ma_nv)
        if nv and isinstance(nv, NVVanPhong):
            so_ngay_cu = nv.so_ng
            nv.so_ng = so_ngay_moi
            nv.tinh_luong_ht()  # Tính lại lương hằng tháng
            print(f"\n✓ Đã cập nhật số ngày làm việc của NV {ma_nv}: {so_ngay_cu} → {so_ngay_moi} ngày")
            return True
        elif nv and isinstance(nv, NVBanHang):
            print(f"\nNhân viên {ma_nv} là nhân viên bán hàng, không có thông tin số ngày làm việc")
        return False

    def tim_nv_theo_ma_internal(self, ma_nv):
        """Tìm nhân viên theo mã (internal method)"""
        for nv in self.ds_nv:
            if nv.ma_nv == ma_nv:
                return nv
        print(f"\nKhông tìm thấy nhân viên có mã {ma_nv}")
        return None

    def tinh_tong_luong_ht(self):
        """Tính tổng tiền lương hằng tháng mà công ty phải trả"""
        tong_luong = sum(nv.luong_ht for nv in self.ds_nv)
        print(f"\n=== TỔNG LƯƠNG HẰNG THÁNG CÔNG TY ===")
        print(f"Tổng tiền lương: {tong_luong:,} VNĐ")
        return tong_luong

    def tim_nv_luong_cb_cao_nhat(self):
        """Tìm nhân viên có lương cơ bản cao nhất"""
        if not self.ds_nv:
            return None

        nv_max_cb = max(self.ds_nv, key=lambda nv: nv.luong_cb)
        print(f"\n=== NHÂN VIÊN CÓ LƯƠNG CƠ BẢN CAO NHẤT ===")
        print(f"Lương cơ bản cao nhất: {nv_max_cb.luong_cb:,} VNĐ")
        if isinstance(nv_max_cb, NVVanPhong):
            nv_max_cb.in_nv_vp()
        else:
            nv_max_cb.in_nv_bh()
        return nv_max_cb

    def tim_nv_bh_luong_ht_thap_nhat(self):
        """Tìm nhân viên bán hàng có lương hằng tháng thấp nhất"""
        nv_ban_hang = [nv for nv in self.ds_nv if isinstance(nv, NVBanHang)]

        if not nv_ban_hang:
            print("\nKhông có nhân viên bán hàng nào")
            return None

        nv_min_bh = min(nv_ban_hang, key=lambda nv: nv.luong_ht)
        print(f"\n=== NHÂN VIÊN BÁN HÀNG CÓ LƯƠNG HẰNG THÁNG THẤP NHẤT ===")
        print(f"Lương hằng tháng thấp nhất: {nv_min_bh.luong_ht:,} VNĐ")
        nv_min_bh.in_nv_bh()
        return nv_min_bh

    def sap_xep_nv_giam_dan_luong_cb(self):
        """Sắp xếp nhân viên giảm dần theo lương cơ bản"""
        self.ds_nv.sort(key=lambda nv: nv.luong_cb, reverse=True)
        print(f"\n=== DANH SÁCH NHÂN VIÊN SAU KHI SẮP XẾP (GIẢM DẦN THEO LƯƠNG CƠ BẢN) ===")
        for i, nv in enumerate(self.ds_nv, 1):
            print(f"{i}. ", end="")
            if isinstance(nv, NVVanPhong):
                nv.in_nv_vp()
            else:
                nv.in_nv_bh()


def menu():
    """Hiển thị menu chức năng"""
    print("\n" + "=" * 50)
    print("         HỆ THỐNG QUẢN LÝ NHÂN VIÊN")
    print("=" * 50)
    print("1.  Khởi tạo dữ liệu nhân viên")
    print("2.  In danh sách nhân viên")
    print("3.  Tính lương hằng tháng")
    print("4.  Tìm nhân viên theo mã")
    print("5.  Tìm lương hằng tháng cao nhất")
    print("6.  Cập nhật lương cơ bản")
    print("7.  Cập nhật số ngày làm việc")
    print("8.  Tính tổng lương hằng tháng")
    print("9.  Tìm NV có lương cơ bản cao nhất")
    print("10. Tìm NV bán hàng có lương HT thấp nhất")
    print("11. Sắp xếp NV giảm dần theo lương CB")
    print("0.  Thoát")
    print("=" * 50)


if __name__ == '__main__':
    ct = CongTy("CITD", "Công ty TNHH Công nghệ thông tin")

    while True:
        menu()
        try:
            lua_chon = int(input("Nhập lựa chọn của bạn: "))

            if lua_chon == 0:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            elif lua_chon == 1:
                ct.init_ds_nv()
                print("✓ Đã khởi tạo dữ liệu nhân viên")
            elif lua_chon == 2:
                ct.print_ds_nv()
            elif lua_chon == 3:
                ct.tinh_luong_ht()
            elif lua_chon == 4:
                ma_nv = int(input("Nhập mã nhân viên cần tìm: "))
                ct.tim_nv_theo_ma(ma_nv)
            elif lua_chon == 5:
                ct.tim_luong_ht_cao_nhat()
            elif lua_chon == 6:
                ma_nv = int(input("Nhập mã nhân viên: "))
                luong_moi = int(input("Nhập lương cơ bản mới: "))
                ct.cap_nhat_luong_cb(ma_nv, luong_moi)
            elif lua_chon == 7:
                ma_nv = int(input("Nhập mã nhân viên văn phòng: "))
                so_ngay = int(input("Nhập số ngày làm việc mới: "))
                ct.cap_nhat_so_ngay_lv(ma_nv, so_ngay)
            elif lua_chon == 8:
                ct.tinh_tong_luong_ht()
            elif lua_chon == 9:
                ct.tim_nv_luong_cb_cao_nhat()
            elif lua_chon == 10:
                ct.tim_nv_bh_luong_ht_thap_nhat()
            elif lua_chon == 11:
                ct.sap_xep_nv_giam_dan_luong_cb()
            else:
                print("Lựa chọn không hợp lệ!")

        except ValueError:
            print("Vui lòng nhập số nguyên!")
        except Exception as e:
            print(f"Đã xảy ra lỗi: {e}")

        input("\nNhấn Enter để tiếp tục...")