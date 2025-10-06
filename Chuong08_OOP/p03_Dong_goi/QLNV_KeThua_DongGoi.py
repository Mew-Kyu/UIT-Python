class NhanVien:
    def __init__(self, ma_nv, ho_ten, luong_cb):
        self._ma_nv = ma_nv
        self._ho_ten = ho_ten
        self._luong_cb = luong_cb
        self._luong_ht = 0

    def in_nv(self):
        print("NV:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht], end=" ")

class NVVanPhong(NhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb, so_ng):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.so_ng = so_ng

    def in_nv(self):
        """Ghi đề hoàn toàn"""
        print("NV:", [self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht, self.so_ng])

    def tinh_luong_ht_nv_vp(self):
        self._luong_ht = self._luong_cb + self.so_ng*180_000

class NVBanHang(NhanVien):
    def __init__(self, ma_nv, ho_ten, luong_cb, so_sp):
        NhanVien.__init__(self, ma_nv, ho_ten, luong_cb)
        self.__so_sp = so_sp

    def in_nv(self):
        """Ghi đề không hoàn toàn"""
        super().in_nv()
        print("In thêm số sản phẩm", self.__so_sp)

    def in_nv_bh(self):
        print([self._ma_nv, self._ho_ten, self._luong_cb, self._luong_ht])

    def tinh_luong_ht_nv_bh(self):
        self._luong_ht = self._luong_cb + self.__so_sp*15_000
        return self._luong_ht

class CongTy:
    def __init__(self, ma_ct, ten_ct):
        self.ma_ct = ma_ct
        self.ten_ct = ten_ct
        self.ds_nv = []

    def init_ds_nv(self):
        nv1 = NVVanPhong(123, 'Nguyen Van A', 6_000_000, 5)
        nv2 = NVBanHang(124, 'Nguyen Van B', 7_000_000, 5)

        self.ds_nv.extend([nv1, nv2])
        self.ds_nv.append(NVVanPhong(124, 'Nguyen Van C', 5_000_000, 5))

        return len(self.ds_nv)

    def print_ds_nv(self):  # [nv1, nv2, nv3, ....]  new *
        """2. In các thông tin của nv trong ct"""
        for nv in self.ds_nv:
            if isinstance(nv, NVVanPhong):
                nv.in_nv()
            elif isinstance(nv, (NVBanHang,)):
                nv.in_nv_bh()

    def tinh_luong_ht(self):  # new *
        """3. Tính lương các nv trong công ty"""
        # [nv1, nv2, nv3, ....]
        for nv in self.ds_nv:
            if isinstance(nv, NVVanPhong):
                nv.tinh_luong_ht_nv_vp()
            elif isinstance(nv, (NVBanHang, )):
                nv.tinh_luong_ht_nv_bh()

    def tim_nv_theo_ma_nv(self, ma_nv):
        """4 Tìm nhân viên theo ma_nv"""
        for nv in self.ds_nv:
            if nv._ma_nv == ma_nv:
                return nv
        return None

    def tim_luong_ht_max(self):  # new *
        """5. Lương hàng tháng cao nhất"""
        m = self.ds_nv[0]._luong_ht
        for nv in self.ds_nv:
            if nv._luong_ht > m:
                m = nv._luong_ht
        return m


if __name__ == '__main__':
    print("Test: 1. Khởi tạo dữ liệu các nhân viên công ty")
    ct = CongTy("CITD", "TT")
    so_nv = ct.init_ds_nv()
    print("\t+ Kết quả:", so_nv, 'nhân viên')

    print("\nTest: 2. In ds nv trong ct:")
    ct.print_ds_nv()

    print("\nTest: 3. Tính lương các nhân viên:")
    ct.tinh_luong_ht()
    ct.print_ds_nv()

    print("\nTest: 4. Tìm nv theo ma_nv:")
    print("\t Tìm 123(yes):", ct.tim_nv_theo_ma_nv(123))
    print("\t Tìm 133(None):", ct.tim_nv_theo_ma_nv(133))

    print("\nTest: 5. Tìm luong_ht cao nhất:")
    print("\t+ Kết quả =", ct.tim_luong_ht_max())


