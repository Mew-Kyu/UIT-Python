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

    def tinh_luong_ht(self):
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

    def tinh_luong_ht(self):
        self._luong_ht = self._luong_cb + self.__so_sp*15_000
        return self._luong_ht


if __name__ == '__main__':
    vp = NVVanPhong(123, 'Nguyen Van A', 6_000_000, 5)
    bh = NVBanHang(124, 'Nguyen Van B', 7_000_000, 5)

    vp.tinh_luong_ht()
    bh.tinh_luong_ht()

    ds = [vp, bh]
    for nv in ds:
        nv.tinh_luong_ht()