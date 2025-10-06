class NhanVien:
    so_nv = 0

    def __init__(self, ma_nv, ho_ten="Cập nhật sau", luong_cb=0, so_ng=0):
        """
        :param ma_nv: phải truyền
        :param ho_ten: không truyền thì "Cập nhật sau"
        :param luong_cb: không truyền thì 0
        :param so_ng: không truyền thì 0
        """
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.luong_cb = luong_cb
        self.so_ng = so_ng
        self.luong_ht = 0

        NhanVien.so_nv += 1

    def __str__(self):
        return str([self.ma_nv, self.ho_ten, self.luong_cb, self.so_ng, self.luong_ht])

    def in_nv(self):
        print("Thông tin nhân viên:")
        print("\t+ Mã nhân viên     :", self.ma_nv)
        print("\t+ Họ tên           :", self.ho_ten)
        print("\t+ Lương cơ bản     :", self.luong_cb)
        print("\t+ Lương hàng tháng :", self.luong_ht)
        print("\t+ Số ngày          :", self.so_ng)

    def tinh_luong_ht(self):
        self.luong_ht = self.luong_cb + self.so_ng * 180_000
        return self.luong_ht

    @classmethod
    def in_so_nv(cls):
        print("Số nhân viên hiện tại:", cls.so_nv)

    @staticmethod
    def tinh_thue_tn(tien):
        print("Thuế thu nhập cá nhân là:", tien * 0.1)


if __name__ == '__main__':
    # Test các trường hợp khác nhau
    print("=== Test tạo nhân viên với đầy đủ thông tin ===")
    nv1 = NhanVien(123, 'Nguyễn Văn A', 6_000_000, 23)
    # nv1.in_nv()
    print(nv1)

    print("=== Test tạo nhân viên thiếu một số thông tin ===")
    nv2 = NhanVien(124, 'Nguyễn Văn B', 7_000_000, 25)
    # nv2.in_so_nv()
    print(nv2)

    print("=== Test tạo nhân viên chỉ có mã nhân viên ===")
    nv3 = NhanVien(125)
    # nv3.in_so_nv()
    print(nv3)

    print("=== Test tạo nhân viên chỉ có mã và tên ===")
    nv4 = NhanVien(126, 'Nguyễn Văn C')
    # nv4.in_so_nv()
    print(nv4)

    # print("=== Test tất cả ===")
    # print(nv1, nv2, nv3, nv4, sep="\n")