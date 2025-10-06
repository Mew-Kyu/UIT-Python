class NhanVien:
    """Lớp cơ sở cho tất cả nhân viên"""

    def __init__(self, ma_nv, ho_ten, luong_cb):
        self.__ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.luong_cb = luong_cb
        self.luong_ht = 0

    def get_ma_nv(self):
        return self.__ma_nv

    def set_ma_nv(self, ma_nv):
        self.__ma_nv = ma_nv

    @property
    def ma_nv(self):
        return self.__ma_nv

    @ma_nv.setter
    def ma_nv(self, ma_nv):
        self.__ma_nv = ma_nv

    def in_nv(self):
        print("NV:", [self.__ma_nv, self.ho_ten, self.luong_cb, self.luong_ht], end=" ")

class NhanVienVanPhong(NhanVien):
    """Lớp nhân viên văn phòng kế thừa từ NhanVien"""

    def __init__(self, ma_nv, ho_ten, luong_cb, so_ngay_lam):
        super().__init__(ma_nv, ho_ten, luong_cb)
        self.so_ngay_lam = so_ngay_lam

    def in_nv_vp(self):
        # Fix: Use the property accessor instead of direct access to the private attribute
        print("NV:", [self.ma_nv, self.ho_ten, self.luong_cb, self.luong_ht, self.so_ngay_lam], end=" ")


if __name__ == '__main__':
    nv = NhanVien(123, 'Nguyen Van A', 10_000_000)
    nv.in_nv()
    # nv.__ma_nv = 456
    nv.ma_nv = 456
    print("In ma nv:", nv.ma_nv)

    vp = NhanVienVanPhong(123, 'Nguyen Van A', 10_000_000, 10)
    vp.in_nv_vp()
