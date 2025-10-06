from abc import ABC, abstractmethod

class AbsNhanVien(ABC):
    @abstractmethod
    def tinh_luong_ht(self):
        pass

class NhanVien(AbsNhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb):
        self._ma_nv = ma_nv
        self._ho_ten = ho_ten
        self._luong_cb = luong_cb
        self._luong_ht = 0

    def __str__(self):
        return  str([self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht])

    def in_nv(self):
        print("NV:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht], end=" ")

    # def tinh_luong_ht(self):
    #     pass

class NVVanPhong(NhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb, so_ng):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.so_ng = so_ng

    def in_nv(self):
        """Ghi đề hoàn toàn"""
        print("NV:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht])

    def tinh_luong_ht(self):
        self._luong_ht = self._luong_cb + self.so_ng*180_000

class NVBanHang(NhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb, so_sp):
        NhanVien.__init__(self, ma_nv, ho_ten, luong_cb)
        self.__so_sp = so_sp

    def in_nv(self):
        """Ghi đề không hoàn toàn"""
        super().in_nv()
        print()

    def in_nv_bh(self):
        print([self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht])

    def tinh_luong_ht(self):
        self._luong_ht = self._luong_cb + self.__so_sp*15_000
        return self._luong_ht

class NVQL(NhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb, he_so_ql):
        NhanVien.__init__(self, ma_nv, ho_ten, luong_cb)
        self.__he_so_ql = he_so_ql

    def tinh_luong_ht(self):
        pass

class Luong:
    def __init__(self, ma_ct, ten_ct):
        self.__ma_ct = ma_ct
        self.__ten_ct = ten_ct
        self.__ds_nv = []

    @property
    def ds_nv(self):
        return self.__ds_nv

    def init_ds_nv(self, ds:list=None):
        """1. Khởi tạo dữ liệu các nv trong công ty"""
        if ds is None:
            nv1 = NVVanPhong(123, 'Nguyen Van A', 6_000_000, 23)
            nv2 = NVBanHang(124, 'Nguyen Van B', 7_000_000, 256)

            self.__ds_nv.extend([nv1, nv2])
            self.__ds_nv.append(NVVanPhong(125, 'Nguyen Van C', 5_000_000, 5))

            return len(self.__ds_nv)
        else:
            pass

    def print_ds_nv(self):  # [nv1, nv2, nv3, ....]  new *
        """2. In các thông tin của nv trong ct"""
        list(map(lambda nv: nv.in_nv(), self.__ds_nv))

    def tinh_luong_ht(self):  # new *
        """3. Tính lương các nv trong công ty"""
        # [nv1, nv2, nv3, ....]
        list(map(lambda nv: nv.tinh_luong_ht(), self.__ds_nv))

    def tim_nv_theo_ma_nv(self, ma_nv):
        """4 Tìm nhân viên theo ma_nv"""
        # [nv1, nv2, nv3, ....]
        for nv in self.__ds_nv:
            if nv._ma_nv == ma_nv:
                return nv

        return None

    def tim_nv_theo_ma_nv_v2(self, ma_nv):
        """4 Tìm nhân viên theo ma_nv"""
        return list(filter(lambda nv: nv._ma_nv == ma_nv, self.__ds_nv))


    def tim_luong_ht_max(self):  # new *
        """5. Lương hàng tháng cao nhất"""
        m = self.__ds_nv[0]._luong_ht
        for nv in self.__ds_nv:
            if nv._luong_ht > m:
                m = nv._luong_ht
        return m


if __name__ == '__main__':

    NVQL(122, "Nguyễn Văn F", 12_000_000, 2.5)

    print("Test: 1. Khởi tạo dữ liệu các nhân viên công ty")
    ct = Luong("CITD", "TT")
    so_nv = ct.init_ds_nv()
    print("\t+ Kết quả:", so_nv, 'nhân viên')

    print("\nTest: 2. Hiển thị danh sách nhân viên trong công ty:")
    ct.print_ds_nv()

    print("\nTest: 3. Tính lương các nhân viên:")
    ct.tinh_luong_ht()
    ct.print_ds_nv()

    print("\nTest: 4. Tìm nhân viên theo mã nhân viên:")
    print("\t Tìm 123(yes):", ct.tim_nv_theo_ma_nv(123))
    print("\t Tìm 133(None):", ct.tim_nv_theo_ma_nv(133))

    print("\t Tìm 123(yes):", ct.tim_nv_theo_ma_nv_v2(123))
    print("\t Tìm 133(None):", ct.tim_nv_theo_ma_nv_v2(133))

    print("\nTest: 5. Tìm luong_ht cao nhất:")
    print("\t+ Kết quả =", ct.tim_luong_ht_max())
