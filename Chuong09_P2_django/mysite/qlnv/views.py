from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import NhanVien
from .QLNV_Luong.QLNV_Luong import Luong

def api_tinh_luong_ht(request):
    #1. Vào models lấy thông tin, lấy data
    data = None

    #2. Gọi module code tính lương
    luong = Luong("Đợt 1", "Tháng 8")
    luong.init_ds_nv(data)
    luong.tinh_luong_ht()

    dt = {
        'ket_qua_thuc_hien': [nv.__dict__ for nv in luong.ds_nv]
    }

    #3. Trả về Json
    return JsonResponse(dt)


def api_get_ds_nv(request):
    #1. Vào model lấy data
    data = NhanVien.objects.all().values()

    #2. Trả về Json
    return JsonResponse(list(data), safe=False)

def api_nhanvien(request):
    #1. Lấy dữ liệu từ Model

    #2. Tính lương



    data = [{
            "ma_nv": 123,
            "luong_ht": 18_500_000.89
    }]

    return JsonResponse(data, safe=False)  # Return the list of employees as JSON

def index(request):
    return render(request, "Xin chào. Bạn đã đến app QLNV")