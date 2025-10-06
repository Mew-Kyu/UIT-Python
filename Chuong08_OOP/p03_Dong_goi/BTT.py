# ================== OOP: Kế thừa + Đóng gói ==================

class NhanVien:
    """Base class"""

    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int):
        # Protected (theo sơ đồ dùng '#')
        self._ma_nv = ma_nv
        self._ho_ten = ho_ten
        self._luong_cb = luong_cb
        self._luong_ht = 0

    # ----------------- Properties (đóng gói kiểu Pythonic) -----------------
    @property
    def ma_nv(self) -> int:
        return self._ma_nv

    @property
    def ho_ten(self) -> str:
        return self._ho_ten

    @property
    def luong_cb(self) -> int:
        return self._luong_cb

    @luong_cb.setter
    def luong_cb(self, value: int):
        if value <= 0:
            raise ValueError("Lương cơ bản phải > 0")
        self._luong_cb = value
        self.tinh_luong_ht()  # auto recalc

    @property
    def luong_ht(self) -> int:
        return self._luong_ht  # read-only bên ngoài

    # ----------------- Abstract-like -----------------
    def tinh_luong_ht(self):
        raise NotImplementedError("Phải override ở class con")

    def in_nv(self):
        raise NotImplementedError("Phải override ở class con")

    def __str__(self):
        return f"NV[{self._ma_nv}] {self._ho_ten} - Lương CB: {self._luong_cb:,} - Lương HT: {self._luong_ht:,}"


class NVVanPhong(NhanVien):
    """Nhân viên Văn Phòng"""

    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int, so_ng: int):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.__so_ng = so_ng  # Private (-)
        self.tinh_luong_ht()

    @property
    def so_ng(self) -> int:
        return self.__so_ng

    @so_ng.setter
    def so_ng(self, value: int):
        if value < 0:
            raise ValueError("Số ngày làm việc phải >= 0")
        self.__so_ng = value
        self.tinh_luong_ht()

    # Theo sơ đồ: hàm riêng cho VP
    def tinh_luong_ht_nv_vp(self):
        self._luong_ht = self.luong_cb + self.so_ng * 150_000

    # Override
    def tinh_luong_ht(self):
        self.tinh_luong_ht_nv_vp()

    def in_nv(self):
        print(
            f"VP[{self.ma_nv}] {self.ho_ten} - LCB: {self.luong_cb:,} - Ngày: {self.so_ng} - LHT: {self.luong_ht:,}"
        )


class NVBanHang(NhanVien):
    """Nhân viên Bán Hàng"""

    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int, so_sp: int):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.__so_sp = so_sp  # Private (-)
        self.tinh_luong_ht()

    @property
    def so_sp(self) -> int:
        return self.__so_sp

    @so_sp.setter
    def so_sp(self, value: int):
        if value < 0:
            raise ValueError("Số sản phẩm phải >= 0")
        self.__so_sp = value
        self.tinh_luong_ht()

    # Theo sơ đồ: hàm riêng cho BH
    def tinh_luong_ht_nv_bh(self):
        self._luong_ht = self.luong_cb + self.so_sp * 18_000

    # Override
    def tinh_luong_ht(self):
        self.tinh_luong_ht_nv_bh()

    def in_nv(self):
        print(
            f"BH[{self.ma_nv}] {self.ho_ten} - LCB: {self.luong_cb:,} - SP: {self.so_sp} - LHT: {self.luong_ht:,}"
        )


class CongTy:
    """Quản lý công ty (đóng gói dữ liệu)"""

    def __init__(self, ma_ct: str, ten_ct: str):
        self.__ma_ct = ma_ct   # Private (-)
        self.__ten_ct = ten_ct
        self.__ds = []         # danh sách nhân viên (private)

    # ----------------- Properties -----------------
    @property
    def ma_ct(self) -> str:
        return self.__ma_ct

    @property
    def ten_ct(self) -> str:
        return self.__ten_ct

    @property
    def so_nv(self) -> int:
        return len(self.__ds)

    @property
    def ds(self):
        """Chỉ-đọc để tránh sửa trực tiếp từ bên ngoài."""
        return tuple(self.__ds)

    # ----------------- Chức năng theo sơ đồ -----------------
    def init_ds_nv(self):
        """+ init_ds_nv()"""
        try:
            ds_mau = [
                NVVanPhong(123, 'Nguyễn Văn A', 6_000_000, 23),
                NVBanHang(124, 'Nguyễn Văn B', 7_000_000, 25),
                NVVanPhong(125, 'Nguyễn Văn C', 5_500_000, 25),
                NVBanHang(126, 'Nguyễn Thị D', 6_500_000, 30),
                NVVanPhong(127, 'Trần Văn E', 8_000_000, 22),
            ]
            self.__ds = ds_mau
            self.tinh_luong_ht()
            print("✓ Đã khởi tạo dữ liệu cho 5 nhân viên")
        except Exception as e:
            print(f"Lỗi khởi tạo dữ liệu: {e}")

    def them_nhan_vien(self, nv: NhanVien):
        """Thêm NV mới (đảm bảo không trùng mã)"""
        if not isinstance(nv, NhanVien):
            print("✗ Đối tượng không phải nhân viên hợp lệ"); return False
        if any(x.ma_nv == nv.ma_nv for x in self.__ds):
            print(f"✗ Mã nhân viên {nv.ma_nv} đã tồn tại"); return False
        self.__ds.append(nv)
        nv.tinh_luong_ht()
        print(f"✓ Đã thêm nhân viên: {nv.ho_ten}")
        return True

    def print_ds_nv(self):
        """+ print_ds_nv() — in theo từng loại"""
        if not self.__ds:
            print("Danh sách nhân viên trống!"); return
        print(f"\n=== DANH SÁCH NHÂN VIÊN CÔNG TY {self.ten_ct} ===")
        nv_vp = [nv for nv in self.__ds if isinstance(nv, NVVanPhong)]
        nv_bh = [nv for nv in self.__ds if isinstance(nv, NVBanHang)]

        if nv_vp:
            print(f"\n📋 NHÂN VIÊN VĂN PHÒNG ({len(nv_vp)} người):")
            for i, nv in enumerate(nv_vp, 1):
                print(f"  {i}. ", end=""); nv.in_nv()

        if nv_bh:
            print(f"\n💼 NHÂN VIÊN BÁN HÀNG ({len(nv_bh)} người):")
            for i, nv in enumerate(nv_bh, 1):
                print(f"  {i}. ", end=""); nv.in_nv()

    def tinh_luong_ht(self):
        """+ tinh_luong_ht() — tính cho toàn bộ DS"""
        for nv in self.__ds:
            nv.tinh_luong_ht()
        print(f"✓ Đã tính lương cho {len(self.__ds)} nhân viên")

    # ----------------- Tiện ích mở rộng (giống bản đầy đủ trước) -----------------
    def __tim_nv_theo_ma(self, ma_nv: int):
        for nv in self.__ds:
            if nv.ma_nv == ma_nv:
                return nv
        return None

    def tim_nv_theo_ma(self, ma_nv: int):
        nv = self.__tim_nv_theo_ma(ma_nv)
        if nv:
            print(f"\n🔍 THÔNG TIN NHÂN VIÊN MÃ {ma_nv}:"); nv.in_nv()
            return nv
        print(f"❌ Không tìm thấy nhân viên có mã {ma_nv}"); return None

    def tim_luong_ht_cao_nhat(self):
        if not self.__ds:
            print("❌ Danh sách nhân viên trống"); return None
        nv_max = max(self.__ds, key=lambda x: x.luong_ht)
        print(f"\n🏆 NHÂN VIÊN CÓ LƯƠNG HẰNG THÁNG CAO NHẤT:")
        print(f"💰 Lương cao nhất: {nv_max.luong_ht:,} VNĐ"); nv_max.in_nv()
        return nv_max

    def cap_nhat_luong_cb(self, ma_nv: int, luong_cb_moi: int):
        nv = self.__tim_nv_theo_ma(ma_nv)
        if not nv: 
            print("❌ Không tìm thấy NV"); return False
        try:
            cu = nv.luong_cb
            nv.luong_cb = luong_cb_moi   # dùng setter property
            print(f"✓ Cập nhật LCB NV {ma_nv}: {cu:,} → {luong_cb_moi:,} VNĐ")
            print(f"✓ Lương HT mới: {nv.luong_ht:,} VNĐ")
            return True
        except ValueError as e:
            print(f"❌ Lỗi: {e}"); return False

    def cap_nhat_so_ngay_lv(self, ma_nv: int, so_ng_moi: int):
        nv = self.__tim_nv_theo_ma(ma_nv)
        if not nv:
            print("❌ Không tìm thấy NV"); return False
        if not isinstance(nv, NVVanPhong):
            print(f"❌ Nhân viên {ma_nv} không phải NV văn phòng"); return False
        try:
            cu = nv.so_ng
            nv.so_ng = so_ng_moi  # setter property
            print(f"✓ Cập nhật số ngày LV NV {ma_nv}: {cu} → {so_ng_moi}")
            print(f"✓ Lương HT mới: {nv.luong_ht:,} VNĐ")
            return True
        except ValueError as e:
            print(f"❌ Lỗi: {e}"); return False

    def tinh_tong_luong_ht(self) -> int:
        if not self.__ds:
            print("❌ Danh sách nhân viên trống"); return 0
        tong = sum(nv.luong_ht for nv in self.__ds)
        print(f"\n💰 TỔNG LƯƠNG HẰNG THÁNG CÔNG TY:")
        print(f"📊 Số nhân viên: {len(self.__ds)}")
        print(f"💵 Tổng tiền lương: {tong:,} VNĐ")
        return tong

    def tim_nv_luong_cb_cao_nhat(self):
        if not self.__ds:
            print("❌ Danh sách nhân viên trống"); return None
        nv_max = max(self.__ds, key=lambda x: x.luong_cb)
        print(f"\n🎯 NHÂN VIÊN CÓ LƯƠNG CƠ BẢN CAO NHẤT:")
        print(f"💰 Lương cơ bản cao nhất: {nv_max.luong_cb:,} VNĐ"); nv_max.in_nv()
        return nv_max

    def tim_nv_bh_luong_ht_thap_nhat(self):
        bh = [nv for nv in self.__ds if isinstance(nv, NVBanHang)]
        if not bh:
            print("❌ Không có nhân viên bán hàng nào"); return None
        nv_min = min(bh, key=lambda x: x.luong_ht)
        print(f"\n📉 NHÂN VIÊN BÁN HÀNG CÓ LƯƠNG HT THẤP NHẤT:")
        print(f"💰 Lương HT thấp nhất: {nv_min.luong_ht:,} VNĐ"); nv_min.in_nv()
        return nv_min

    def sap_xep_nv_giam_dan_luong_cb(self):
        if not self.__ds:
            print("❌ Danh sách nhân viên trống"); return
        self.__ds.sort(key=lambda x: x.luong_cb, reverse=True)
        print(f"\n📋 DANH SÁCH NHÂN VIÊN SAU SẮP XẾP (GIẢM DẦN THEO LƯƠNG CB):")
        for i, nv in enumerate(self.__ds, 1):
            print(f"  {i:2d}. ", end=""); nv.in_nv()

    def thong_ke_nhan_vien(self):
        if not self.__ds:
            print("❌ Danh sách nhân viên trống"); return
        vp = sum(isinstance(nv, NVVanPhong) for nv in self.__ds)
        bh = sum(isinstance(nv, NVBanHang) for nv in self.__ds)
        tong = sum(nv.luong_ht for nv in self.__ds)
        print(f"\n📊 THỐNG KÊ NHÂN VIÊN CÔNG TY {self.ten_ct}:")
        print(f"👥 Tổng số nhân viên: {len(self.__ds)}")
        print(f"📋 Nhân viên văn phòng: {vp}")
        print(f"💼 Nhân viên bán hàng: {bh}")
        print(f"💰 Tổng lương phải trả: {tong:,} VNĐ")


# ================== CLI đơn giản ==================
def menu():
    print("\n" + "=" * 60)
    print("🏢         HỆ THỐNG QUẢN LÝ NHÂN VIÊN OOP")
    print("           (Kế thừa & Đóng gói với @property)")
    print("=" * 60)
    print("1️⃣   Khởi tạo dữ liệu nhân viên")
    print("2️⃣   In danh sách nhân viên")
    print("3️⃣   Tính lương hằng tháng")
    print("4️⃣   Tìm nhân viên theo mã")
    print("5️⃣   Tìm lương hằng tháng cao nhất")
    print("6️⃣   Cập nhật lương cơ bản")
    print("7️⃣   Cập nhật số ngày làm việc (NV VP)")
    print("8️⃣   Tính tổng lương hằng tháng")
    print("9️⃣   Tìm NV có lương cơ bản cao nhất")
    print("🔟  Tìm NV bán hàng có lương HT thấp nhất")
    print("1️⃣1️⃣  Sắp xếp NV giảm dần theo lương CB")
    print("1️⃣2️⃣  Thống kê tổng quan")
    print("1️⃣3️⃣  Thêm nhân viên mới")
    print("0️⃣   Thoát chương trình")
    print("=" * 60)


def them_nv_moi(ct: CongTy):
    try:
        print("\n📝 THÊM NHÂN VIÊN MỚI:")
        ma_nv = int(input("Nhập mã nhân viên: "))
        ho_ten = input("Nhập họ tên: ").strip()
        luong_cb = int(input("Nhập lương cơ bản: "))

        print("Chọn loại nhân viên:")
        print("1. Nhân viên văn phòng")
        print("2. Nhân viên bán hàng")
        loai = int(input("Nhập lựa chọn (1/2): "))

        if loai == 1:
            so_ng = int(input("Nhập số ngày làm việc: "))
            nv = NVVanPhong(ma_nv, ho_ten, luong_cb, so_ng)
        elif loai == 2:
            so_sp = int(input("Nhập số sản phẩm bán được: "))
            nv = NVBanHang(ma_nv, ho_ten, luong_cb, so_sp)
        else:
            print("❌ Lựa chọn không hợp lệ!"); return
        ct.them_nhan_vien(nv)

    except ValueError:
        print("❌ Vui lòng nhập đúng định dạng số!")
    except Exception as e:
        print(f"❌ Đã xảy ra lỗi: {e}")


if __name__ == '__main__':
    ct = CongTy("CITD", "Công ty TNHH Công nghệ Thông tin")
    print("🎉 Chào mừng đến với Hệ thống Quản lý Nhân viên!")

    while True:
        menu()
        try:
            ch = input("👉 Nhập lựa chọn của bạn: ").strip()

            if ch == '0':
                print("👋 Cảm ơn bạn đã sử dụng hệ thống!"); break
            elif ch == '1':
                ct.init_ds_nv()
            elif ch == '2':
                ct.print_ds_nv()
            elif ch == '3':
                ct.tinh_luong_ht()
            elif ch == '4':
                ma = int(input("🔍 Nhập mã nhân viên cần tìm: "))
                ct.tim_nv_theo_ma(ma)
            elif ch == '5':
                ct.tim_luong_ht_cao_nhat()
            elif ch == '6':
                ma = int(input("👤 Nhập mã nhân viên: "))
                lcb = int(input("💰 Nhập lương cơ bản mới: "))
                ct.cap_nhat_luong_cb(ma, lcb)
            elif ch == '7':
                ma = int(input("👤 Nhập mã nhân viên văn phòng: "))
                so_ng = int(input("📅 Nhập số ngày làm việc mới: "))
                ct.cap_nhat_so_ngay_lv(ma, so_ng)
            elif ch == '8':
                ct.tinh_tong_luong_ht()
            elif ch == '9':
                ct.tim_nv_luong_cb_cao_nhat()
            elif ch == '10':
                ct.tim_nv_bh_luong_ht_thap_nhat()
            elif ch == '11':
                ct.sap_xep_nv_giam_dan_luong_cb()
            elif ch == '12':
                ct.thong_ke_nhan_vien()
            elif ch == '13':
                them_nv_moi(ct)
            else:
                print("❌ Lựa chọn không hợp lệ! Vui lòng chọn từ 0-13")

        except ValueError:
            print("❌ Vui lòng nhập số nguyên hợp lệ!")
        except KeyboardInterrupt:
            print("\n👋 Chương trình đã bị dừng bởi người dùng!"); break
        except Exception as e:
            print(f"❌ Đã xảy ra lỗi: {e}")

        input("\n⏸️  Nhấn Enter để tiếp tục...")
