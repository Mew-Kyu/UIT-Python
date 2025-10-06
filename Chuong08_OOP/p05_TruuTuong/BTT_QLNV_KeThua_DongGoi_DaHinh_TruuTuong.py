from abc import ABC, abstractmethod
from typing import List, Optional


# ============ CLASS TRỪU TƯỢNG ============

class AbsNhanVien(ABC):
    @abstractmethod
    def tinh_luong_ht(self) -> int:
        """Tính lương hàng tháng và trả về kết quả"""
        pass

    @abstractmethod
    def in_nv(self) -> None:
        """In thông tin nhân viên"""
        pass


# ============ CLASS CHA ============

class NhanVien(AbsNhanVien):
    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int):
        # dùng 1 gạch dưới (protected) để con có thể truy cập
        self._ma_nv = ma_nv
        self._ho_ten = ho_ten
        self._luong_cb = luong_cb
        self._luong_ht = 0

    # ---- property ----
    @property
    def ma_nv(self): return self._ma_nv

    @property
    def ho_ten(self): return self._ho_ten

    @property
    def luong_cb(self): return self._luong_cb

    @luong_cb.setter
    def luong_cb(self, value: int):
        if value <= 0:
            raise ValueError("Lương cơ bản phải > 0")
        self._luong_cb = value
        self.tinh_luong_ht()  # tự động cập nhật

    @property
    def luong_ht(self): return self._luong_ht

    def in_nv(self):
        print("NV:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht], end=" ")

    def tinh_luong_ht(self) -> int:
        return self._luong_ht

    def __repr__(self):
        return f"{self.__class__.__name__}(ma={self._ma_nv}, ten='{self._ho_ten}', cb={self._luong_cb}, ht={self._luong_ht})"


# ============ CLASS CON ============

class NVVanPhong(NhanVien):
    DON_GIA_NGAY = 150_000

    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int, so_ng: int = 0):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.so_ng = so_ng  # số ngày làm việc

    def in_nv(self):
        # ghi đè hoàn toàn
        print("NVVP:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht, self.so_ng])

    def tinh_luong_ht(self) -> int:
        self._luong_ht = int(self._luong_cb + self.so_ng * self.DON_GIA_NGAY)
        return self._luong_ht


class NVBanHang(NhanVien):
    DON_GIA_SP = 18_000

    def __init__(self, ma_nv: int, ho_ten: str, luong_cb: int, so_sp: int = 0):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.__so_sp = so_sp  # private

    @property
    def so_sp(self): return self.__so_sp

    @so_sp.setter
    def so_sp(self, value: int):
        if value < 0:
            raise ValueError("Số sản phẩm không âm")
        self.__so_sp = value
        self.tinh_luong_ht()

    def in_nv(self):
        # ghi đè không hoàn toàn
        super().in_nv()
        print(" | so_sp:", self.__so_sp)

    def in_nv_bh(self):
        print("NVBH:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht, self.__so_sp])

    def tinh_luong_ht(self) -> int:
        self._luong_ht = int(self._luong_cb + self.__so_sp * self.DON_GIA_SP)
        return self._luong_ht


# ============ CÔNG TY ============

class CongTy:
    def __init__(self, ma_ct: str, ten_ct: str):
        self._ma_ct = ma_ct
        self._ten_ct = ten_ct
        self.__ds_nv: List[NhanVien] = []

    # 1) Khởi tạo tự động (chỉ cung cấp maNV, hoTen, luongCB)
    #    so_ng/so_sp mặc định = 0, sẽ cập nhật ở chức năng 6-7
    def init_ds_nv(self) -> int:
        self.__ds_nv = [
            NVVanPhong(101, "Nguyen Van A", 6_000_000),
            NVBanHang(102, "Nguyen Van B", 5_800_000),
            NVVanPhong(103, "Tran Thi C", 5_500_000),
            NVBanHang(104, "Le Van D", 6_200_000),
            NVVanPhong(105, "Pham Thi E", 7_000_000),
        ]
        return len(self.__ds_nv)

    # 2) In danh sách nhân viên
    def print_ds_nv(self):
        list(map(lambda nv: nv.in_nv(), self.__ds_nv))

    # 3) Tính lương hàng tháng tất cả NV
    def tinh_luong_ht(self):
        list(map(lambda nv: nv.tinh_luong_ht(), self.__ds_nv))

    # 4) Tìm NV theo mã
    def tim_nv_theo_ma_nv(self, ma_nv: int) -> Optional[NhanVien]:
        for nv in self.__ds_nv:
            if nv.ma_nv == ma_nv:
                return nv
        return None

    def tim_nv_theo_ma_nv_v2(self, ma_nv: int) -> List[NhanVien]:
        return list(filter(lambda nv: nv.ma_nv == ma_nv, self.__ds_nv))

    # 5) Cập nhật lương cơ bản theo mã
    def cap_nhat_luong_cb(self, ma_nv: int, luong_moi: int) -> bool:
        nv = self.tim_nv_theo_ma_nv(ma_nv)
        if not nv:
            return False
        nv.luong_cb = luong_moi  # setter sẽ tự tính lại lương_ht
        return True

    # 6) Cập nhật số ngày làm của NV văn phòng theo mã
    def cap_nhat_ngay_lam_vp(self, ma_nv: int, so_ng: int) -> bool:
        nv = self.tim_nv_theo_ma_nv(ma_nv)
        if not nv or not isinstance(nv, NVVanPhong):
            return False
        if so_ng < 0:
            raise ValueError("Số ngày làm không âm")
        nv.so_ng = so_ng
        nv.tinh_luong_ht()
        return True

    # 7) Cập nhật số sản phẩm của NV bán hàng theo mã
    def cap_nhat_sp_bh(self, ma_nv: int, so_sp: int) -> bool:
        nv = self.tim_nv_theo_ma_nv(ma_nv)
        if not nv or not isinstance(nv, NVBanHang):
            return False
        nv.so_sp = so_sp  # setter tự tính lại
        return True

    # 8) Tìm NV có lương hàng tháng thấp nhất
    def tim_nv_luong_thap_nhat(self) -> List[NhanVien]:
        if not self.__ds_nv:
            return []
        # đảm bảo đã có lương_ht
        self.tinh_luong_ht()
        mn = min(nv.luong_ht for nv in self.__ds_nv)
        return [nv for nv in self.__ds_nv if nv.luong_ht == mn]


# ============ DEMO ============

if __name__ == "__main__":
    print("Test 1. Khởi tạo dữ liệu:")
    ct = CongTy("CITD", "Cong Ty Demo")
    so_nv = ct.init_ds_nv()
    print("\tSố NV:", so_nv)

    print("\nTest 2. In danh sách NV (chưa có công, sản phẩm):")
    ct.print_ds_nv()

    print("\nTest 3. Tính lương hiện tại:")
    ct.tinh_luong_ht()
    ct.print_ds_nv()

    print("\nTest 4. Tìm NV theo mã:")
    print("\tTìm 103  ->", ct.tim_nv_theo_ma_nv(103))
    print("\tTìm 999  ->", ct.tim_nv_theo_ma_nv(999))

    print("\nTest 5. Cập nhật lương cơ bản NV 104 lên 6.800.000:")
    print("\tKết quả:", ct.cap_nhat_luong_cb(104, 6_800_000))
    ct.print_ds_nv()

    print("\nTest 6. Cập nhật số ngày làm NVVP (mã 101) = 12 ngày:")
    print("\tKết quả:", ct.cap_nhat_ngay_lam_vp(101, 12))
    ct.print_ds_nv()

    print("\nTest 7. Cập nhật số SP NVBH (mã 102) = 50 SP:")
    print("\tKết quả:", ct.cap_nhat_sp_bh(102, 50))
    ct.print_ds_nv()

    print("\nTest 8. NV có lương hàng tháng thấp nhất:")
    thap_nhat = ct.tim_nv_luong_thap_nhat()
    for nv in thap_nhat:
        nv.in_nv()
        print()
